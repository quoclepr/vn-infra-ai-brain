from pathlib import Path
import tempfile
import asyncio
# -*- coding: utf-8 -*-
"""
wf_post_plan_auto_dispatch.py — Antigravity Dynamic Workflow (run_workflow).
Cơ chế tiết kiệm hạn mức & an toàn hồ sơ:
1. Bảo toàn tuyệt đối 01_MASTER/ (Read-Only).
2. Python Preflight cục bộ (chạy thực tế audit_boq_excel.py & khao_sat_validator.py)
   trước khi gọi tác tử AI, lưu kết quả vào 02_DRAFT/workflow_checkpoint.json.
3. Chạy tuần tự mặc định (pipeline) để tránh HTTP 429 RESOURCE_EXHAUSTED.
4. Lưu điểm nối tiếp (02_DRAFT/workflow_checkpoint.json) khi dừng giữa chừng.
5. Vòng Auto-Heal tối đa 2 vòng (MAX_HEAL_ROUNDS = 2).
6. Tách riêng chênh lệch lỗi P1 khỏi tổng chênh lệch toàn bảng; gắn [CAN BO SUNG] cho mọi thiếu sót.
"""
import glob
import json
import os
import subprocess
import sys

MAX_HEAL_ROUNDS = 2
BRAIN_SCRIPTS_DIR = r"D:\CLAUDE\vn-infra-ai-brain\scripts"

project_dir = args.get("project_dir", "")
approved_plan = args.get("approved_plan", "Theo phương án mới nhất đã chốt trong GEMINI.md / 02_DRAFT.")
resume = bool(args.get("resume", True))

if not project_dir or not os.path.isdir(project_dir):
    raise ValueError(f"Thư mục dự án không hợp lệ: {project_dir}")

cfg_path = os.path.join(project_dir, "WORKFLOW_CONFIG.json")
cfg = {}
if os.path.exists(cfg_path):
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

domain = cfg.get("domain", "DD")
stage = cfg.get("stage", "TKBVTC")
cad_unit = cfg.get("cad_unit", "mm (Tổng MB: m)")
region = cfg.get("region", "Vùng III (Khánh Hòa - QĐ 646)")
standards = ", ".join(cfg.get("standards", []))

draft_dir = os.path.join(project_dir, "02_DRAFT")
os.makedirs(draft_dir, exist_ok=True)
ckpt_path = os.path.join(draft_dir, "workflow_checkpoint.json")
ckpt = {"preflight": {}, "workers": {}, "qa_rounds": []}
if resume and os.path.exists(ckpt_path):
    with open(ckpt_path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
        ckpt.update(loaded)
        ckpt.setdefault("preflight", {})
        ckpt.setdefault("workers", {})
        ckpt.setdefault("qa_rounds", [])

def save_ckpt():
    root = Path(project_dir).resolve() / "02_DRAFT"
    root.mkdir(parents=True, exist_ok=True)
    ckpt_target = root / "workflow_checkpoint.json"
    if ckpt_target.is_symlink():
        raise ValueError("Checkpoint khong duoc la symlink.")
    fd, temporary = tempfile.mkstemp(prefix=".checkpoint-", suffix=".json", dir=str(root))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(ckpt, stream, ensure_ascii=False, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, str(ckpt_target))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _ensure_project_config_guard():
    missing = []
    for key in ("domain", "stage", "region"):
        val = globals().get(key)
        if not val or str(val).strip() in ("", "DD/mm", "CHUA_XAC_DINH"):
            missing.append(key)
            globals()[key] = "CHUA_XAC_DINH"
    if not globals().get("standards"):
        missing.append("standards")
    if missing and isinstance(globals().get("ckpt"), dict):
        cbs = globals()["ckpt"].setdefault("can_bo_sung", [])
        msg = f"[CAN BO SUNG] Thieu cau hinh du an: {', '.join(missing)}"
        if msg not in cbs:
            cbs.append(msg)


def _evaluate_verdict(qa_obj, preflight_obj):
    cbs = []
    if isinstance(globals().get("ckpt"), dict):
        cbs.extend(globals()["ckpt"].get("can_bo_sung") or [])
    if isinstance(preflight_obj, dict):
        cbs.extend(preflight_obj.get("can_bo_sung") or [])
    if isinstance(qa_obj, dict):
        cbs.extend(qa_obj.get("can_bo_sung") or [])
    red = int((qa_obj or {}).get("red_count", 1))
    orange = int((qa_obj or {}).get("orange_count", 1))
    pf_ok = (preflight_obj or {}).get("status") == "COMPLETED"
    if red == 0 and orange == 0 and pf_ok and len(cbs) == 0:
        return "DAT"
    return "CHUA_DU_CO_SO_KET_LUAN"


def run_local_python_preflight():
    results = {"excel_audits": [], "khao_sat_audits": [], "skipped": []}
    audit_script = os.path.join(BRAIN_SCRIPTS_DIR, "audit_boq_excel.py")
    ks_script = os.path.join(BRAIN_SCRIPTS_DIR, "khao_sat_validator.py")

    if os.path.exists(audit_script):
        xlsx_files = [
            p for p in glob.glob(os.path.join(project_dir, "**", "*.xlsx"), recursive=True)
            if not os.path.basename(p).startswith("~$")
        ][:5]
        for xf in xlsx_files:
            proc = subprocess.run(
                [sys.executable, audit_script, xf, "--max-items", "15"],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60
            )
            results["excel_audits"].append({
                "file": xf,
                "returncode": proc.returncode,
                "output_tail": (proc.stdout or proc.stderr)[-1500:],
            })
    else:
        results["skipped"].append("audit_boq_excel.py không tồn tại")

    if os.path.exists(ks_script):
        csv_files = [
            p for p in glob.glob(os.path.join(project_dir, "**", "*.csv"), recursive=True)
            if any(k in os.path.basename(p).lower() for k in ("diem_do", "khao_sat", "survey", "ks_"))
        ][:3]
        for idx, cf in enumerate(csv_files, 1):
            out_json = os.path.join(draft_dir, f"preflight_ks_{idx}.json")
            proc = subprocess.run(
                [sys.executable, ks_script, "--input", cf, "--out", out_json],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60
            )
            results["khao_sat_audits"].append({
                "file": cf,
                "out_json": out_json,
                "returncode": proc.returncode,
                "output_tail": (proc.stdout or proc.stderr)[-1000:],
            })
    else:
        results["skipped"].append("khao_sat_validator.py không tồn tại")

    return results

phase("1. Python Preflight Cục Bộ & Khóa Cấu Hình")
log(f"Dự án: {project_dir} | {domain} | {stage} | {region}")
if not ckpt["preflight"] or not resume:
    ckpt["preflight"] = run_local_python_preflight()
    save_ckpt()
else:
    log("[RESUME] Dùng lại kết quả Python preflight đã lưu trong checkpoint.")
log(f"Preflight xong: {len(ckpt['preflight'].get('excel_audits', []))} Excel, {len(ckpt['preflight'].get('khao_sat_audits', []))} CSV khảo sát.")

preflight_summary = json.dumps(ckpt["preflight"], ensure_ascii=False)[:4000]

WORKER_SCHEMA = {
    "type": "object",
    "properties": {
        "role": {"type": "string"},
        "status": {"type": "string"},
        "outputs": {"type": "array", "items": {"type": "string"}},
        "key_numbers": {"type": "string"},
        "can_bo_sung": {"type": "array", "items": {"type": "string"}},
        "open_items": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["role", "status", "outputs", "key_numbers", "can_bo_sung"],
}

QA_SCHEMA = {
    "type": "object",
    "properties": {
        "red_count": {"type": "integer"},
        "orange_count": {"type": "integer"},
        "yellow_count": {"type": "integer"},
        "p1_diff": {"type": "string"},
        "total_diff": {"type": "string"},
        "can_bo_sung": {"type": "array", "items": {"type": "string"}},
        "findings": {"type": "array", "items": {"type": "string"}},
        "verdict": {"type": "string"},
    },
    "required": ["red_count", "orange_count", "yellow_count", "p1_diff", "total_diff", "can_bo_sung", "findings", "verdict"],
}

COMMON_RULES = (
    "QUY TẮC BẮT BUỘC: (1) TUYỆT ĐỐI KHÔNG sửa đè 01_MASTER/ hoặc file gốc; chỉ ghi vào 02_DRAFT/ hoặc bản sao; "
    "(2) Tách riêng chênh lệch lỗi P1 khỏi tổng chênh lệch toàn bảng; "
    "(3) Gắn nhãn [CAN BO SUNG] cho mọi dữ liệu/chứng từ/chữ ký/dấu còn thiếu (điền vào trường can_bo_sung)."
)

if stage == "THAM_TRA":
    tasks = [
        {
            "role": "CAD & Ground-Truth Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | CAD unit: {cad_unit}).\n"
                f"Phạm vi: {approved_plan}\n{COMMON_RULES}\n"
                "Nhiệm vụ: Đối chiếu bản vẽ PDF/DWG gốc với thuyết minh/dự toán; ghi nhận sai khác & [CAN BO SUNG]."
            ),
        },
        {
            "role": "BOQ & Estimate Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | {region}).\n"
                f"Phạm vi: {approved_plan}\n{COMMON_RULES}\n"
                f"Kết quả Python Preflight cục bộ:\n{preflight_summary}\n\n"
                "Nhiệm vụ: Kiểm toán Excel dự toán & THKP giữ nguyên cấu trúc bảng gốc, tách sheet cước VC nếu cần, "
                "kiểm bẫy 100m/100m3, QĐ 646, PL VIII TT 38/2026, bảo hiểm VAT 10% (NĐ 220/2026). "
                "Tách riêng chênh lệch lỗi P1 khỏi tổng chênh lệch toàn bảng."
            ),
        },
        {
            "role": "Legal & Report Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | Tiêu chuẩn: {standards}).\n"
                f"Phạm vi: {approved_plan}\n{COMMON_RULES}\n"
                "Nhiệm vụ: Kiểm đếm pháp lý, rà văn bản hết hiệu lực, kiểm tra chữ ký/dấu ([CAN BO SUNG] nếu thiếu) và phân cấp Đỏ/Cam/Vàng."
            ),
        },
    ]
else:
    tasks = [
        {
            "role": "CAD & BOQ Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | CAD unit: {cad_unit}).\n"
                f"Phương án chốt: {approved_plan}\n{COMMON_RULES}\n"
                f"Kết quả Python Preflight cục bộ:\n{preflight_summary}\n\n"
                "Nhiệm vụ: Cập nhật bản vẽ (vào 02_DRAFT/ hoặc bản mới), chạy Python bóc khối lượng từ DXF/DWG."
            ),
        },
        {
            "role": "Cost & Estimate Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | {region}).\n"
                f"Phương án chốt: {approved_plan}\n{COMMON_RULES}\n"
                f"Kết quả Python Preflight cục bộ:\n{preflight_summary}\n\n"
                "Nhiệm vụ: Cập nhật dự toán/TMĐT theo TT 36-38/2026, QĐ 646, bảo hiểm VAT 10%; chạy Python kiểm toán 0 lỗi."
            ),
        },
        {
            "role": "Technical Doc & Legal Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | Tiêu chuẩn: {standards}).\n"
                f"Phương án chốt: {approved_plan}\n{COMMON_RULES}\n"
                "Nhiệm vụ: Cập nhật Thuyết minh/Tờ trình (.docx/.pdf) khớp 0 đồng, gắn [CAN BO SUNG] nếu thiếu chứng từ/chữ ký."
            ),
        },
    ]

phase("2. Thực Thi Tuần Tự Có Điểm Nối Tiếp (Tiết Kiệm Hạn Mức)")
async def run_worker_with_ckpt(t):
    rname = t["role"]
    if rname in ckpt["workers"]:
        log(f"[RESUME] Bỏ qua {rname} (đã có trong checkpoint)")
        return ckpt["workers"][rname]
    res = await checkpointed_agent(f"worker:{rname}", role=rname, prompt=t["prompt"], schema=WORKER_SCHEMA)
    ckpt["workers"][rname] = res
    save_ckpt()
    log(f"[{rname}] {res['status']} | {res['key_numbers']}")
    return res


async def checkpointed_agent(step, *, repair=False, timeout_s=180, **request):
    calls = ckpt.setdefault("agent_steps", {})
    previous = calls.get(step, {})

    if previous.get("state") == "DONE":
        return previous["result"]

    if repair:
        if previous:
            raise RuntimeError(
                "[CAN BO SUNG] Luot sua chua ro ket qua; xac minh truoc khi goi lai."
            )
        if "heal_rounds_used" not in ckpt and any(
            str(key).startswith("Auto-Heal_") for key in ckpt.get("workers", {})
        ):
            raise RuntimeError(
                "[CAN BO SUNG] Checkpoint cu chua xac dinh duoc so luot sua da dung."
            )
        used = int(ckpt.get("heal_rounds_used", 0))
        if used >= MAX_HEAL_ROUNDS:
            raise RuntimeError("Da het toi da 2 luot sua.")
        ckpt["heal_rounds_used"] = used + 1

    calls[step] = {"state": "RUNNING", "role": request.get("role", step)}
    save_ckpt()

    try:
        result = await asyncio.wait_for(agent(**request), timeout=timeout_s)
    except BaseException as error:
        calls[step].update(state="INTERRUPTED", error=type(error).__name__)
        save_ckpt()
        raise

    calls[step].update(state="DONE", result=result)
    save_ckpt()
    return result


async def _wrapped_flow():
    _ensure_project_config_guard()
    worker_results = await pipeline(tasks, run_worker_with_ckpt)

    phase("3. Kiểm Toán Độc Lập 5 Lớp & Auto-Heal (Tối Đa 2 Vòng)")
    qa_res = None
    for heal_round in range(1, MAX_HEAL_ROUNDS + 1):
        qa_prompt = (
            f"Bạn là AI 2 — QA Auditor độc lập cho dự án {project_dir} ({domain} | {stage}).\n"
            f"{COMMON_RULES}\n"
            f"Kết quả tác tử AI 1:\n{json.dumps(worker_results, ensure_ascii=False, indent=2)}\n"
            "Kiểm tra chéo 5 lớp, tách riêng p1_diff khỏi total_diff, gắn [CAN BO SUNG] cho mục thiếu."
        )
        qa_res = await checkpointed_agent(f"qa:{heal_round}", role=f"QA Auditor Vòng {heal_round}", prompt=qa_prompt, schema=QA_SCHEMA)
        ckpt["qa_rounds"].append({"round": heal_round, "qa": qa_res})
        save_ckpt()
        log(f"QA Vòng {heal_round}: RED={qa_res.get('red_count', 'CHUA_XAC_DINH')}, ORANGE={qa_res.get('orange_count', 'CHUA_XAC_DINH')}, P1={qa_res.get('p1_diff', 'CHUA_XAC_DINH')}, TỔNG={qa_res.get('total_diff', 'CHUA_XAC_DINH')}")

        if int(qa_res.get("red_count", 1) or 1) == 0 and int(qa_res.get("orange_count", 1) or 1) == 0:
            break
        if heal_round >= MAX_HEAL_ROUNDS:
            log(f"Đạt giới hạn tối đa {MAX_HEAL_ROUNDS} vòng sửa — dừng để Kỹ sư xem xét.")
            break

        fix_prompt = (
            f"Vòng sửa {heal_round}/{MAX_HEAL_ROUNDS} cho {project_dir}.\n{COMMON_RULES}\n"
            f"Sửa lỗi RED/ORANGE:\n{json.dumps(qa_res.get("findings", []), ensure_ascii=False, indent=2)}"
        )
        fix_res = await checkpointed_agent(f"heal:{heal_round}", repair=True, role=f"Auto-Heal Vòng {heal_round}", prompt=fix_prompt, schema=WORKER_SCHEMA)
        ckpt["workers"][f"Auto-Heal_{heal_round}"] = fix_res
        save_ckpt()

    phase("4. Tổng Hợp Trình Kỹ Sư Duyệt")
    print(json.dumps({
        "project_dir": project_dir,
        "classification": f"{domain} | {stage} | {region}",
        "checkpoint": ckpt_path,
        "preflight_summary": {
            "excel_count": len(ckpt["preflight"].get("excel_audits", [])),
            "ks_count": len(ckpt["preflight"].get("khao_sat_audits", [])),
        },
        "worker_results": worker_results,
        "qa_summary": qa_res,
    }, ensure_ascii=False, indent=2))

def _run_async_flow(coro):
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(coro)
    return asyncio.ensure_future(coro)


_run_async_flow(_wrapped_flow())





