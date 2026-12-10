# -*- coding: utf-8 -*-
"""
wf_post_plan_auto_dispatch.py — Antigravity Dynamic Workflow (run_workflow).
Tự động phân việc đa tác tử (CAD/BOQ + Dự toán + Thuyết minh/Tờ trình -> AI 2 QA 5 lớp
-> Auto-Heal nếu còn RED/ORANGE -> Trình Kỹ sư duyệt) ngay sau khi chốt phương án.

Args:
  project_dir (str): Thư mục gốc dự án (chứa WORKFLOW_CONFIG.json / GEMINI.md).
  approved_plan (str): Tóm tắt hoặc đường dẫn file phương án đã chốt.
"""
import json
import os

project_dir = args.get("project_dir", "")
approved_plan = args.get("approved_plan", "Theo phương án mới nhất đã chốt trong GEMINI.md / 02_DRAFT.")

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

phase("1. Khóa Cấu Hình & Phân Công Bộ Môn")
log(f"Dự án: {project_dir}")
log(f"Phân loại: {domain} | {stage} | Đơn vị CAD: {cad_unit} | {region}")
log(f"Phương án chốt: {approved_plan}")

WORKER_SCHEMA = {
    "type": "object",
    "properties": {
        "role": {"type": "string"},
        "status": {"type": "string"},
        "outputs": {"type": "array", "items": {"type": "string"}},
        "key_numbers": {"type": "string"},
        "open_items": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["role", "status", "outputs", "key_numbers"],
}

QA_SCHEMA = {
    "type": "object",
    "properties": {
        "red_count": {"type": "integer"},
        "orange_count": {"type": "integer"},
        "yellow_count": {"type": "integer"},
        "findings": {"type": "array", "items": {"type": "string"}},
        "verdict": {"type": "string"},
    },
    "required": ["red_count", "orange_count", "yellow_count", "findings", "verdict"],
}

if stage == "THAM_TRA":
    tasks = [
        {
            "role": "CAD & Ground-Truth Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | CAD unit: {cad_unit}).\n"
                f"Phạm vi: {approved_plan}\n"
                "NGUYÊN TẮC: KHÔNG sửa đè file gốc.\n"
                "Nhiệm vụ: Kiểm tra bản vẽ PDF/DWG gốc (quy cách TCVN, tuyến/đường ống/kết cấu, bảng khối lượng trên bản vẽ) "
                "và ghi nhận các sai khác hoặc điểm cần làm rõ so với thuyết minh/dự toán."
            ),
        },
        {
            "role": "BOQ & Estimate Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | {region}).\n"
                f"Phạm vi: {approved_plan}\n"
                "NGUYÊN TẮC: KHÔNG sửa đè file gốc.\n"
                "Nhiệm vụ: Dùng Python đọc kiểm toàn bộ file Excel dự toán & THKP gốc: kiểm tra công thức, "
                "bẫy đơn vị (100m/100m3), vùng lương QĐ 646, hệ số PL VIII TT 38/2026, bảo hiểm VAT 10% (NĐ 220/2026), "
                "dự phòng âm hoặc cứng. Ghi rõ các con số phát hiện."
            ),
        },
        {
            "role": "Legal & Report Auditor",
            "prompt": (
                f"Dự án THẨM TRA: {project_dir} ({domain} | {stage} | Tiêu chuẩn: {standards}).\n"
                f"Phạm vi: {approved_plan}\n"
                "Nhiệm vụ: Kiểm đếm pháp lý trong Thuyết minh & Báo cáo thẩm tra hiện có (cấm NĐ 10/2021, TT 11-13/2021, "
                "TCVN hết hiệu lực), kiểm tra cấu trúc báo cáo thẩm tra và tổng hợp tồn tại phân cấp Đỏ/Cam/Vàng."
            ),
        },
    ]
else:
    tasks = [
        {
            "role": "CAD & BOQ Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | CAD unit: {cad_unit}).\n"
                f"Phương án đã chốt: {approved_plan}\n"
                "Nhiệm vụ: (1) Cập nhật bản vẽ CAD/DXF theo đúng phương án chốt (không đè file gốc 01_MASTER), "
                "(2) Chạy Python bóc lại khối lượng chuẩn xác từ hình học DXF/DWG, "
                "(3) Xuất ảnh/PDF kiểm tra trực quan không đè chữ."
            ),
        },
        {
            "role": "Cost & Estimate Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | {region}).\n"
                f"Phương án đã chốt: {approved_plan}\n"
                "Nhiệm vụ: (1) Cập nhật bảng khối lượng & dự toán Excel/Bắc Nam theo đúng TT 36-38/2026/TT-BXD, "
                "QĐ 646/QĐ-SXD, kiểm tra nội suy PL VIII & bảo hiểm VAT 10% (NĐ 220/2026), "
                "(2) Tính lại qua Excel COM và chạy audit_boq_excel.py đạt 0 lỗi công thức."
            ),
        },
        {
            "role": "Technical Doc & Legal Engineer",
            "prompt": (
                f"Dự án: {project_dir} ({domain} | {stage} | Tiêu chuẩn: {standards}).\n"
                f"Phương án đã chốt: {approved_plan}\n"
                "Nhiệm vụ: (1) Cập nhật Thuyết minh / Tờ trình (.docx/.pdf) giữ nguyên cấu trúc chuẩn, "
                "(2) Đồng bộ tuyệt đối 0 đồng với bảng TMĐT/dự toán, "
                "(3) Kiểm tra không còn văn bản hết hiệu lực (NĐ 10/2021, TT 11-13/2021, TCVN 5738:2021)."
            ),
        },
    ]

phase("2. Thực Thi Song Song Các Bộ Môn (AI 1)")
worker_results = await parallel(
    tasks,
    lambda t: agent(role=t["role"], prompt=t["prompt"], schema=WORKER_SCHEMA),
)
for res in worker_results:
    log(f"[{res['role']}] {res['status']} | Outputs: {res['outputs']} | Số liệu: {res['key_numbers']}")

phase("3. Kiểm Toán Độc Lập 5 Lớp & Auto-Heal (AI 2 QA Auditor)")
qa_prompt = (
    f"Bạn là AI 2 — QA Auditor độc lập cho dự án {project_dir} ({domain} | {stage}).\n"
    f"Kết quả từ 3 tác tử AI 1:\n{json.dumps(worker_results, ensure_ascii=False, indent=2)}\n\n"
    "Hãy kiểm tra chéo 3 chiều (Bản vẽ CAD/PDF <-> Thuyết minh/Tờ trình <-> Dự toán Excel) theo đủ 5 lớp: "
    "(1) Ground-Truth CAD, (2) Số học & Bẫy Excel, (3) Logic lời văn & Pháp quy, (4) Kỹ thuật/PCCC, (5) Trình bày TCVN. "
    "Đếm chính xác red_count, orange_count, yellow_count và liệt kê findings."
)
qa_res = await agent(role="QA Auditor (AI 2)", prompt=qa_prompt, schema=QA_SCHEMA)
log(f"QA Vòng 1: RED={qa_res['red_count']}, ORANGE={qa_res['orange_count']}, YELLOW={qa_res['yellow_count']} | {qa_res['verdict']}")

if qa_res["red_count"] > 0 or qa_res["orange_count"] > 0:
    phase("3B. Auto-Heal Lỗi RED/ORANGE & Tái Kiểm")
    fix_prompt = (
        f"Sửa dứt điểm toàn bộ lỗi RED/ORANGE sau đây trên file nguồn dự án {project_dir} "
        f"và đồng bộ lại Bản vẽ <-> Dự toán <-> Thuyết minh:\n"
        f"{json.dumps(qa_res['findings'], ensure_ascii=False, indent=2)}"
    )
    fix_res = await agent(role="Auto-Heal Fixer (AI 1)", prompt=fix_prompt, schema=WORKER_SCHEMA)
    log(f"Auto-Heal: {fix_res['status']} | {fix_res['outputs']}")

    qa_res = await agent(
        role="QA Auditor Re-check (AI 2)",
        prompt=f"Tái kiểm 5 lớp sau Auto-Heal cho {project_dir}. Fixer report: {json.dumps(fix_res, ensure_ascii=False)}",
        schema=QA_SCHEMA,
    )
    log(f"QA Sau Sửa: RED={qa_res['red_count']}, ORANGE={qa_res['orange_count']}, YELLOW={qa_res['yellow_count']} | {qa_res['verdict']}")

phase("4. Tổng Hợp Trình Kỹ Sư Duyệt")
final_package = {
    "project_dir": project_dir,
    "classification": f"{domain} | {stage} | {region}",
    "worker_results": worker_results,
    "qa_summary": qa_res,
}
print(json.dumps(final_package, ensure_ascii=False, indent=2))
