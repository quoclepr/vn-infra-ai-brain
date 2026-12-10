#!/usr/bin/env python3
"""
Multi-AI Orchestrator (Gemini + Claude + ChatGPT) for VN-INFRA-CONSULTING.

Calls official Google Gemini, Anthropic Claude, and OpenAI ChatGPT APIs
using pure `requests` (no extra SDK required), grounded in the shared
BRAIN.md and the target project's GEMINI.md / 00_NhatKy_QuyetDinh.md.

Modes:
  - panel : Ask all available models the same prompt in parallel and save a
            side-by-side comparison report.
  - role  : Assign PMO roles (Claude = Technical Execution, ChatGPT = Independent
            Risk/BOQ Review, Gemini = PMO Synthesis & Standard Compliance).
  - ask   : Query a single provider (--ai gemini|claude|chatgpt).

Use --dry-run to build and save the context pack without calling external APIs.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import os
from pathlib import Path
from typing import Any

import requests

BRAIN_PATH = Path(__file__).resolve().parent.parent / "BRAIN.md"

DEFAULT_MODELS = {
    "gemini": "gemini-4-neon",
    "claude": "claude-sonnet-4-20250514",
    "chatgpt": "gpt-4o",
}

ROLE_INSTRUCTIONS = {
    "claude": (
        "VAI TRÒ: KỸ SƯ THỰC THI KỸ THUẬT (AI 1). "
        "Tập trung giải pháp kỹ thuật, tính toán, code Python/AutoLISP và thuyết minh chi tiết."
    ),
    "chatgpt": (
        "VAI TRÒ: PHẢN BIỆN ĐỘC LẬP & KIỂM SOÁT RỦI RO/DỰ TOÁN. "
        "Tìm điểm mù, bẫy đơn vị/số học, thiếu sót pháp lý và phản biện giải pháp."
    ),
    "gemini": (
        "VAI TRÒ: GIÁM ĐỐC ĐIỀU HÀNH DỰ ÁN (PMO) & KIỂM TRA TIÊU CHUẨN. "
        "Đối chiếu tiêu chuẩn hiện hành (từ 01/07/2026), cổng Stage-Gate và đề xuất quyết định chốt."
    ),
}


def read_text_safe(path: Path, max_chars: int = 12000) -> str:
    if not path.exists() or not path.is_file():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    if len(text) > max_chars:
        return text[:max_chars] + f"\n\n[... đã rút gọn ở {max_chars} ký tự ...]"
    return text


def build_context(proj_dir: Path, extra_files: list[Path]) -> str:
    parts: list[str] = []
    brain = read_text_safe(BRAIN_PATH, 10000)
    if brain:
        parts.append(f"=== SHARED BRAIN (BRAIN.md) ===\n{brain}")

    for fname in ("GEMINI.md", "00_NhatKy_QuyetDinh.md"):
        content = read_text_safe(proj_dir / fname, 10000)
        if content:
            parts.append(f"=== PROJECT {fname} ===\n{content}")

    for fpath in extra_files:
        content = read_text_safe(fpath, 10000)
        if content:
            parts.append(f"=== FILE: {fpath.name} ===\n{content}")

    if not parts:
        parts.append(f"Thư mục dự án: {proj_dir} (chưa có GEMINI.md).")
    return "\n\n".join(parts)


def call_gemini(prompt: str, context: str, model: str, timeout: int = 90) -> dict[str, Any]:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return {"ok": False, "error": "Thiếu biến môi trường GEMINI_API_KEY"}

    url = "https://generativelanguage.googleapis.com/v1/interactions"
    payload = {
        "model": model,
        "input": f"{context}\n\n=== YÊU CẦU ===\n{prompt}",
    }
    try:
        resp = requests.post(
            url,
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json=payload,
            timeout=timeout,
        )
        if resp.status_code >= 400:
            return {"ok": False, "error": f"HTTP {resp.status_code}: {resp.text[:400]}"}
        data = resp.json()
        outputs = data.get("outputs") or []
        text = "\n".join(
            item.get("text", "") for item in outputs if isinstance(item, dict) and item.get("text")
        ).strip()
        return {"ok": True, "text": text or str(data)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def call_claude(prompt: str, context: str, model: str, timeout: int = 90) -> dict[str, Any]:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        return {"ok": False, "error": "Thiếu biến môi trường ANTHROPIC_API_KEY"}

    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    payload = {
        "model": model,
        "max_tokens": 4096,
        "system": context,
        "messages": [{"role": "user", "content": prompt}],
    }
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if resp.status_code >= 400:
            return {"ok": False, "error": f"HTTP {resp.status_code}: {resp.text[:400]}"}
        data = resp.json()
        blocks = data.get("content") or []
        text = "\n".join(
            b.get("text", "") for b in blocks if isinstance(b, dict) and b.get("type") == "text"
        ).strip()
        return {"ok": True, "text": text or str(data)}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def call_chatgpt(prompt: str, context: str, model: str, timeout: int = 90) -> dict[str, Any]:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return {"ok": False, "error": "Thiếu biến môi trường OPENAI_API_KEY"}

    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": context},
            {"role": "user", "content": prompt},
        ],
    }
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
        if resp.status_code >= 400:
            return {"ok": False, "error": f"HTTP {resp.status_code}: {resp.text[:400]}"}
        data = resp.json()
        choices = data.get("choices") or []
        text = choices[0]["message"]["content"].strip() if choices else str(data)
        return {"ok": True, "text": text}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


CALLERS = {
    "gemini": call_gemini,
    "claude": call_claude,
    "chatgpt": call_chatgpt,
}


def run_orchestration(
    proj_dir: Path,
    prompt: str,
    mode: str,
    target_ai: str,
    models: dict[str, str],
    extra_files: list[Path],
    dry_run: bool,
) -> Path:
    context = build_context(proj_dir, extra_files)
    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = proj_dir / "05_ThamTra_RaSoat" if (proj_dir / "05_ThamTra_RaSoat").exists() else proj_dir
    out_path = out_dir / f"{stamp}_MULTI_AI_{mode.upper()}.md"

    targets = [target_ai] if mode == "ask" else ["gemini", "claude", "chatgpt"]
    lines = [
        f"# BÁO CÁO ĐIỀU PHỐI ĐA AI ({mode.upper()}) — {stamp}",
        "",
        f"- **Thư mục dự án:** `{proj_dir}`",
        f"- **Yêu cầu:** {prompt}",
        "",
    ]

    if dry_run:
        lines.extend([
            "## Chế độ Dry-Run (Chưa gọi API)",
            f"- Độ dài ngữ cảnh đã nạp: `{len(context)}` ký tự.",
            f"- Các AI mục tiêu: {', '.join(targets)}",
            "",
            "```text",
            context[:3000],
            "```",
        ])
        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path

    results: dict[str, dict[str, Any]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(targets)) as pool:
        futures = {}
        for ai_name in targets:
            ai_prompt = (
                f"{ROLE_INSTRUCTIONS[ai_name]}\n\n{prompt}" if mode == "role" else prompt
            )
            futures[pool.submit(CALLERS[ai_name], ai_prompt, context, models[ai_name])] = ai_name
        for fut in concurrent.futures.as_completed(futures):
            ai_name = futures[fut]
            results[ai_name] = fut.result()

    for ai_name in targets:
        res = results[ai_name]
        lines.append(f"## {ai_name.upper()} (`{models[ai_name]}`)")
        if res.get("ok"):
            lines.append(res["text"])
        else:
            lines.append(f"> **[KHÔNG GỌI ĐƯỢC]:** {res.get('error')}")
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Điều phối Gemini, Claude, ChatGPT cho dự án thiết kế.")
    parser.add_argument("--proj", required=True, type=Path, help="Đường dẫn thư mục dự án")
    parser.add_argument("--prompt", required=True, help="Nội dung yêu cầu / bài toán cần điều phối")
    parser.add_argument("--mode", choices=["panel", "role", "ask"], default="role")
    parser.add_argument("--ai", choices=["gemini", "claude", "chatgpt"], default="gemini")
    parser.add_argument("--files", nargs="*", type=Path, default=[], help="File đính kèm thêm vào ngữ cảnh")
    parser.add_argument("--gemini-model", default=DEFAULT_MODELS["gemini"])
    parser.add_argument("--claude-model", default=DEFAULT_MODELS["claude"])
    parser.add_argument("--chatgpt-model", default=DEFAULT_MODELS["chatgpt"])
    parser.add_argument("--dry-run", action="store_true", help="Chỉ đóng gói ngữ cảnh kiểm tra, không gọi API")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    models = {
        "gemini": args.gemini_model,
        "claude": args.claude_model,
        "chatgpt": args.chatgpt_model,
    }
    out_path = run_orchestration(
        proj_dir=args.proj.resolve(),
        prompt=args.prompt,
        mode=args.mode,
        target_ai=args.ai,
        models=models,
        extra_files=[f.resolve() for f in args.files],
        dry_run=args.dry_run,
    )
    print(f"REPORT_WRITTEN={out_path}")


if __name__ == "__main__":
    main()
