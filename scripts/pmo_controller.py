"""
Bộ điều khiển PMO chuẩn hóa cho Gemini (Deterministic Stage-Gate & Báo cáo điều hành):
- Đọc trạng thái dự án (project_master_state.json), RAID Log, Change Request Log
- Đọc kết quả kiểm tra Khảo sát (qa_khao_sat.json) và Thẩm tra Dự toán (ket_qua_doi_soat.summary.json) nếu có
- Kiểm tra điều kiện cứng để mở cổng chuyển giai đoạn (Stage-Gate G0 -> G4)
- Xuất Báo cáo điều hành dự án dạng Markdown (pmo_status_report.md) để Gemini trình Ban Giám đốc / Chủ đầu tư.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def evaluate_pmo(base_dir: Path, ks_qa_path: Path | None, dt_summary_path: Path | None, out_md: Path) -> dict:
    state = json.loads((base_dir / "pmo" / "project_master_state.json").read_text(encoding="utf-8"))
    raid_rows = read_csv_rows(base_dir / "pmo" / "raid_log.csv")
    cr_rows = read_csv_rows(base_dir / "pmo" / "change_request_log.csv")

    open_p1_raid = [r for r in raid_rows if r.get("Trang_Thai", "").upper() == "OPEN" and r.get("Muc_Do", "").upper() == "P1"]
    pending_crs = [c for c in cr_rows if c.get("Trang_Thai", "").upper() == "PENDING_APPROVAL"]

    ks_qa = json.loads(ks_qa_path.read_text(encoding="utf-8")) if (ks_qa_path and ks_qa_path.exists()) else None
    dt_sum = json.loads(dt_summary_path.read_text(encoding="utf-8")) if (dt_summary_path and dt_summary_path.exists()) else None

    blockers = []
    if open_p1_raid:
        blockers.append(f"Còn {len(open_p1_raid)} điểm nghẽn RAID mức P1 chưa đóng.")
    if ks_qa and ks_qa.get("ket_luan_qa") != "DAT_KIEM_TRA_SO_BO":
        blockers.append(
            f"Khảo sát địa hình chưa đạt QA ({ks_qa.get('so_cap_diem_trung_toa_do', 0)} điểm trùng, "
            f"{ks_qa.get('so_diem_dot_bien_cao_do', 0)} điểm đột biến cao độ)."
        )
    if dt_sum and dt_sum.get("so_loi_P1_nghiem_trong", 0) > 0:
        blockers.append(
            f"Thẩm tra dự toán còn {dt_sum['so_loi_P1_nghiem_trong']} lỗi P1 "
            f"(chênh lệch {dt_sum['tong_tang_giam_vnd']:+,} VND)."
        )
    if pending_crs:
        blockers.append(f"Còn {len(pending_crs)} phiếu yêu cầu thay đổi (CR) chờ Ban Giám đốc phê duyệt.")

    gate_decision = "CHAN_CHUYEN_CONG" if blockers else "DU_DIEU_KIEN_MO_CONG"

    lines = [
        f"# BÁO CÁO ĐIỀU HÀNH DỰ ÁN — {state['project_code']}",
        "",
        f"- **Tên dự án:** {state['project_name']}",
        f"- **Cổng giai đoạn hiện tại:** `{state['current_gate']}`",
        f"- **Phạm vi lĩnh vực:** {', '.join(state['disciplines_in_scope'])}",
        f"- **Trạng thái kiểm duyệt cổng (Stage-Gate):** **{gate_decision}**",
        "",
        "## 1. Tiến độ các cổng giai đoạn (Stage-Gate)",
        "| Cổng | Tên mốc giai đoạn | Hạn chót | Trạng thái |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for m in state["milestones"]:
        lines.append(f"| {m['gate']} | {m['name']} | {m['due_date']} | {m['status']} |")

    lines.append("")
    lines.append("## 2. Điểm nghẽn chặn chuyển cổng (Blockers)")
    if blockers:
        for b in blockers:
            lines.append(f"- **[CHẶN]** {b}")
    else:
        lines.append("- Không có điểm nghẽn P1. Đủ điều kiện trình duyệt chuyển cổng giai đoạn tiếp theo.")

    if open_p1_raid:
        lines.append("")
        lines.append("## 3. Danh sách RAID mức P1 đang mở")
        lines.append("| Mã | Loại | Lĩnh vực | Mô tả | Phụ trách | Hạn xử lý |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for r in open_p1_raid:
            lines.append(
                f"| {r['Ma_RAID']} | {r['Loai']} | {r['Linh_Vuc']} | {r['Mo_Ta']} | {r['Nguoi_Phu_Trach']} | {r['Han_Xu_Ly']} |"
            )

    if pending_crs:
        lines.append("")
        lines.append("## 4. Yêu cầu thay đổi (Change Requests) chờ duyệt")
        lines.append("| Mã CR | Nội dung | Bộ môn ảnh hưởng | Tiến độ (ngày) | Dự toán (VND) |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for c in pending_crs:
            lines.append(
                f"| {c['Ma_CR']} | {c['Noi_Dung_Thay_Doi']} | {c['Bo_Mon_Anh_Huong']} | {c['Tac_Dong_Tien_Do_Ngay']} | {c['Tac_Dong_Du_Toan_VND']} |"
            )

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return {
        "project_code": state["project_code"],
        "current_gate": state["current_gate"],
        "gate_decision": gate_decision,
        "blocker_count": len(blockers),
        "blockers": blockers,
        "report_md": str(out_md),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Kiểm tra Stage-Gate và xuất Báo cáo điều hành PMO cho Gemini")
    parser.add_argument("--base-dir", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--ks-qa", type=Path, default=None, help="Tệp JSON kết quả khao_sat_validator.py")
    parser.add_argument("--dt-summary", type=Path, default=None, help="Tệp JSON kết quả tham_tra_reconciler.py")
    parser.add_argument("--out", type=Path, required=True, help="Tệp Markdown báo cáo điều hành xuất ra")
    args = parser.parse_args()

    result = evaluate_pmo(args.base_dir, args.ks_qa, args.dt_summary, args.out)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
