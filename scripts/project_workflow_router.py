# -*- coding: utf-8 -*-
"""
project_workflow_router.py — Tự động phân loại dự án (Lĩnh vực × Giai đoạn),
khởi tạo bộ não dự án (GEMINI.md, WORKFLOW_CONFIG.json) và sinh script chạy
pipeline tự động (RUN_PIPELINE.ps1) tương ứng với từng loại dự án.
"""
import argparse
import json
import os
import re
from datetime import datetime

BRAIN_SCRIPTS_DIR = r"D:\CLAUDE\vn-infra-ai-brain\scripts"

DOMAINS = {
    "GT": {
        "name": "Giao thông & ATGT",
        "cad_unit": "m",
        "standards": ["TCVN 4054:2005", "TCVN 10380:2014", "TCVN 13592:2022", "TCCS 38:2022/TCĐBVN", "QCVN 41:2024/BGTVT", "Luật Đường bộ 35/2024/QH15"],
        "forbidden": ["QCVN 06:2022/BXD", "TCVN 5687:2024", "Đơn vị mm cho bình đồ tuyến"],
    },
    "DD": {
        "name": "Dân dụng & Công trình công cộng",
        "cad_unit": "mm (Tổng MB VN-2000: m)",
        "standards": ["QCVN 06:2022/BXD (SĐ 1:2023)", "NĐ 105/2025/NĐ-CP", "NĐ 347/2026/NĐ-CP", "TCVN 3890:2023", "TCVN 7568-14:2025", "QCVN 10:2024/BXD", "TCVN 5574:2018", "TCVN 5575:2024"],
        "forbidden": ["TCVN 4054:2005", "TCVN 10380:2014", "TDT VNRoad", "TCVN 5738:2021"],
    },
    "EL": {
        "name": "Điện & Chiếu sáng",
        "cad_unit": "m (Chi tiết tủ: mm)",
        "standards": ["TT 02/2025/TT-BCT", "QĐ 278/QĐ-EVN", "TCVN 13608:2023", "TCVN 9385:2012", "QCVN 12:2014/BXD"],
        "forbidden": ["Áp dụng bảng tỷ lệ Dân dụng cho HTKT", "Gộp bảo hiểm vào nội suy tư vấn"],
    },
    "HT": {
        "name": "Hạ tầng kỹ thuật & Cấp thoát nước",
        "cad_unit": "m",
        "standards": ["QCVN 07:2023/BXD", "TCVN 13606:2023", "TCVN 7957:2023"],
        "forbidden": ["Áp dụng bảng tỷ lệ Dân dụng cho HTKT"],
    },
    "TL": {
        "name": "Thủy lợi & Nạo vét",
        "cad_unit": "m",
        "standards": ["TCVN 4118:2012", "TCVN 8421:2010", "QCVN 04-05:2022/BNNPTNT"],
        "forbidden": ["Định mức đường bộ / dân dụng"],
    },
    "QH": {
        "name": "Quy hoạch & Khảo sát địa hình",
        "cad_unit": "m",
        "standards": ["QCVN 01:2021/BXD (chuyển tiếp 01:2026 từ 01/01/2027)", "TCVN 9401:2024", "TCVN 9398:2026"],
        "forbidden": ["Dùng TCVN 9398:2012 đã hủy"],
    },
}

STAGES = {
    "BCDX": {
        "name": "Báo cáo đề xuất chủ trương đầu tư",
        "steps": ["1. Hiện trạng & Bình đồ VN-2000", "2. Bảng KL sơ bộ", "3. Khái toán TMĐT trong trần vốn", "4. Báo cáo ĐXCTĐT (.docx/.pdf)"],
        "scripts": ["snapshot_project.py", "audit_boq_excel.py"],
    },
    "TKBVTC": {
        "name": "Lập BCKTKT / TKBVTC & Dự toán (2 AI khép vòng)",
        "steps": ["1. Cổng G1 Hiện trạng & KS", "2. Cổng G2 Phương án & Hình học", "3. Cổng G3–G4 CAD + BOQ Python + Bắc Nam (TT 36–38/2026)", "4. AI 2 QA 5 lớp & Xuất hồ sơ"],
        "scripts": ["snapshot_project.py", "khao_sat_validator.py", "pmo_controller.py", "audit_boq_excel.py"],
    },
    "THAM_TRA": {
        "name": "Thẩm tra hồ sơ Thiết kế & Dự toán",
        "steps": ["1. Khóa bản gốc (Read-Only) & Hash", "2. Kiểm đếm pháp lý", "3. Kiểm toán Python BOQ/THKP (- THAM TRA.xls)", "4. Đối chiếu Ground-Truth CAD & Xuất BC"],
        "scripts": ["snapshot_project.py", "audit_boq_excel.py", "tham_tra_reconciler.py"],
    },
    "QUY_HOACH": {
        "name": "Đồ án Quy hoạch & Đánh giá đa tiêu chí (MCA)",
        "steps": ["1. Kiểm tra nền GIS/VN-2000", "2. Cân bằng sử dụng đất Python", "3. Ma trận MCA so sánh phương án", "4. Thuyết minh & Bản vẽ trình hội đồng"],
        "scripts": ["snapshot_project.py", "khao_sat_validator.py", "mca_scoring.py"],
    },
}


def auto_detect(project_dir: str, hint: str = ""):
    text = (os.path.basename(os.path.abspath(project_dir)) + " " + hint).lower()
    # Stage
    if any(k in text for k in ["tham tra", "thẩm tra", "tham_tra"]):
        stage = "THAM_TRA"
    elif any(k in text for k in ["chu truong", "chủ trương", "bcdx", "de xuat"]):
        stage = "BCDX"
    elif any(k in text for k in ["quy hoach", "quy hoạch", "qhct", "1_500", "1/500"]):
        stage = "QUY_HOACH"
    else:
        stage = "TKBVTC"

    # Domain
    if any(k in text for k in ["hoi truong", "hội trường", "nha van hoa", "tru so", "trụ sở", "cho ", "chợ ", "truong hoc"]):
        domain = "DD"
    elif any(k in text for k in ["chieu sang", "chiếu sáng", "dien ", "điện ", "nlmt", "220w"]):
        domain = "EL"
    elif any(k in text for k in ["kenh", "kênh", "nao vet", "nạo vét", "thuy loi", "tuoi", "tưới"]):
        domain = "TL"
    elif any(k in text for k in ["cap nuoc", "cấp nước", "thoat nuoc", "htkt"]):
        domain = "HT"
    elif any(k in text for k in ["quy hoach", "quy hoạch", "qhct", "khao sat", "dinh vi"]):
        domain = "QH"
    else:
        domain = "GT"

    # Region (Khanh Hoa Vung II vs Vung III)
    if any(k in text for k in ["bao an", "bảo an", "cam linh", "phan rang", "nha trang", "cam ranh"]):
        region = "Vùng II (Khánh Hòa - QĐ 646)"
    else:
        region = "Vùng III (Khánh Hòa - QĐ 646)"
    return domain, stage, region


def build_pipeline_ps1(project_dir: str, domain: str, stage: str) -> str:
    scripts = list(STAGES[stage]["scripts"])
    if domain == "GT" and stage == "TKBVTC":
        scripts.append("auto_audit_heal_alignment.py")

    lines = [
        "# -*- coding: utf-8 -*-",
        f"# AUTO-GENERATED PIPELINE | Domain: {domain} | Stage: {stage}",
        f'$ProjectDir = "{os.path.abspath(project_dir)}"',
        f'$BrainScripts = "{BRAIN_SCRIPTS_DIR}"',
        'Write-Host "=== KHOI CHAY PIPELINE TU DONG: ' + f'{domain} / {stage}' + ' ===" -ForegroundColor Cyan',
        "",
    ]
    for s in scripts:
        spath = os.path.join(BRAIN_SCRIPTS_DIR, s)
        lines.append(f'if (Test-Path "{spath}") {{')
        lines.append(f'    Write-Host "-> San sang script: {s}" -ForegroundColor Green')
        lines.append(f'    python "{spath}" --help 2>$null | Out-Null')
        lines.append("}")
    lines.append('Write-Host "=== DA KIEM TRA CHUOI CONG CU CHUAN ===" -ForegroundColor Cyan')
    return "\n".join(lines) + "\n"


def init_project(project_dir: str, domain: str, stage: str, region: str):
    os.makedirs(project_dir, exist_ok=True)
    for sub in ["01_MASTER", "02_DRAFT", "03_XUAT_BAN", "04_XUAT_BAN_LAN_1"]:
        os.makedirs(os.path.join(project_dir, sub), exist_ok=True)

    d_info = DOMAINS[domain]
    s_info = STAGES[stage]
    cfg = {
        "project_dir": os.path.abspath(project_dir),
        "domain": domain,
        "domain_name": d_info["name"],
        "stage": stage,
        "stage_name": s_info["name"],
        "cad_unit": d_info["cad_unit"],
        "region": region,
        "standards": d_info["standards"],
        "forbidden": d_info["forbidden"],
        "read_only_zones": ["01_MASTER", "2026"],
        "pipeline_scripts": s_info["scripts"],
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    cfg_path = os.path.join(project_dir, "WORKFLOW_CONFIG.json")
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)

    gemini_path = os.path.join(project_dir, "GEMINI.md")
    if not os.path.exists(gemini_path):
        gemini_md = f"""# BỘ NÃO DỰ ÁN — {os.path.basename(os.path.abspath(project_dir))}

- **[Phân loại tự động]:** Nhóm `{domain}` ({d_info['name']}) | Quy trình: `{stage}` ({s_info['name']})
- **Đơn vị bản vẽ CAD:** `{d_info['cad_unit']}` | **Địa bàn / Vùng lương:** `{region}` | **Hệ tọa độ:** `VN-2000 KTT 108°15'`
- **Tiêu chuẩn bắt buộc:** {', '.join(d_info['standards'])}
- **⛔ Cấm nhầm lẫn:** {', '.join(d_info['forbidden'])}
- **Vùng chỉ đọc (Read-Only):** `01_MASTER/` (tuyệt đối không sửa đè hồ sơ gốc).
- **Quy trình thực thi:** {' → '.join(s_info['steps'])}

## QUY TẮC VẬN HÀNH & AN TOÀN HẠN MỨC (CẬP NHẬT 2026)
- **Bảo vệ tệp gốc:** `01_MASTER/` luôn ở chế độ chỉ đọc; mọi sản phẩm AI/script ghi vào `02_DRAFT/`, chỉ chuyển sang `03_XUAT_BAN/` khi đạt QA Gate.
- **Tiết kiệm AI credits:** ưu tiên chạy kiểm định Python cục bộ trước khi gọi mô hình AI; chạy tuần tự từng nhánh theo mặc định (không chạy 3 tác tử song song trừ khi bật cờ rõ ràng); khi dừng giữa chừng do hết credits/lỗi thì lưu tiến độ để nối tiếp đúng bước, tối đa 2 vòng sửa tự động.
- **Chống suy diễn & tách lỗi:** tuyệt đối không tự bịa số liệu khảo sát, tọa độ, cao độ, đơn giá hay căn cứ pháp lý; mọi thông tin/chứng từ/chữ ký/dấu còn thiếu gắn `[CAN BO SUNG]`. Tách riêng tổng chênh lệch do lỗi `P1` khỏi tổng chênh lệch toàn bảng; giữ nguyên cấu trúc bảng gốc khi thẩm tra, tách sheet tính cước vận chuyển và kiểm soát chặt trần kinh phí.
- **Hệ quy chiếu & pháp lý:** mặc định VN-2000 kinh tuyến trục `108°15'`, cao độ Hòn Dấu tại Khánh Hòa; đơn vị vẽ `mm` cho Dân dụng (`DD`), `m` cho `KS/GT/TL/HT/QH`, ghi rõ `mm` hoặc `m` cho Điện (`EL`). Đối chiếu quy chuẩn/văn bản hiệu lực năm 2026 (như `QCVN 41:2024/BGTVT`) và lưu ý mốc chuyển tiếp `QCVN 01:2026/BXD` từ `01/01/2027`.
"""
        with open(gemini_path, "w", encoding="utf-8") as f:
            f.write(gemini_md)

    ps1_path = os.path.join(project_dir, "RUN_PIPELINE.ps1")
    with open(ps1_path, "w", encoding="utf-8") as f:
        f.write(build_pipeline_ps1(project_dir, domain, stage))

    return cfg_path, gemini_path, ps1_path


def main():
    parser = argparse.ArgumentParser(description="Tự động phân loại & khởi tạo quy trình dự án")
    parser.add_argument("project_dir", help="Thư mục gốc dự án")
    parser.add_argument("--domain", choices=list(DOMAINS.keys()), help="Ép mã lĩnh vực")
    parser.add_argument("--stage", choices=list(STAGES.keys()), help="Ép quy trình giai đoạn")
    parser.add_argument("--hint", default="", help="Từ khóa mô tả thêm để nhận diện")
    args = parser.parse_args()

    det_d, det_s, region = auto_detect(args.project_dir, args.hint)
    domain = args.domain or det_d
    stage = args.stage or det_s

    cfg_path, gemini_path, ps1_path = init_project(args.project_dir, domain, stage, region)
    print(f"[PHÂN LOẠI]: {domain} ({DOMAINS[domain]['name']}) | {stage} ({STAGES[stage]['name']}) | {region}")
    print(f"[CREATED]: {cfg_path}")
    print(f"[GEMINI]:  {gemini_path}")
    print(f"[SCRIPT]:  {ps1_path}")


if __name__ == "__main__":
    main()
