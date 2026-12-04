"""
Công cụ đối soát khối lượng thẩm tra tự động (Deterministic Python):
So sánh khối lượng đo bóc độc lập từ AutoCAD 2024 (CAD MCP) với bảng khối lượng Dự toán (Excel CSV).
Xuất ra bảng chênh lệch CSV + tóm tắt JSON để Gemini Chủ trì Thẩm tra rà soát và lập Báo cáo thẩm tra.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def load_csv_by_key(path: Path, key_col: str) -> dict[str, dict[str, str]]:
    data: dict[str, dict[str, str]] = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = row[key_col].strip()
            if key:
                data[key] = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
    return data


def reconcile(cad_path: Path, boq_path: Path, out_csv: Path, tolerance_pct: float = 2.0) -> dict:
    cad_map = load_csv_by_key(cad_path, "item_code")
    boq_map = load_csv_by_key(boq_path, "item_code")
    all_codes = sorted(set(cad_map.keys()) | set(boq_map.keys()))

    rows = []
    total_boq_vnd = 0.0
    total_cad_vnd = 0.0
    total_delta_vnd = 0.0
    p1_count = 0
    p2_count = 0

    for code in all_codes:
        c = cad_map.get(code)
        b = boq_map.get(code)
        ten = (b or c).get("ten_cong_tac", "")
        ma_dm = (b or {}).get("ma_dinh_muc", "")
        cad_unit = (c or {}).get("don_vi", "")
        boq_unit = (b or {}).get("don_vi", "")
        cad_qty = float(c["khoi_luong_cad"]) if c and c.get("khoi_luong_cad") else 0.0
        boq_qty = float(b["khoi_luong_du_toan"]) if b and b.get("khoi_luong_du_toan") else 0.0
        unit_price = float(b["don_gia_vnd"]) if b and b.get("don_gia_vnd") else 0.0

        boq_val = boq_qty * unit_price
        cad_val = cad_qty * unit_price
        delta_qty = cad_qty - boq_qty
        delta_vnd = cad_val - boq_val
        delta_pct = ((delta_qty / boq_qty) * 100.0) if boq_qty != 0 else (100.0 if cad_qty != 0 else 0.0)

        total_boq_vnd += boq_val
        total_cad_vnd += cad_val
        total_delta_vnd += delta_vnd

        flags = []
        severity = "DAT"
        if c is None:
            flags.append("Co trong Du toan nhung KHONG thay tren ban ve CAD")
            severity = "P1"
        elif b is None:
            flags.append("Co tren ban ve CAD nhung THIEU trong Du toan")
            severity = "P1"
        else:
            if cad_unit.lower() != boq_unit.lower():
                flags.append(f"Lech don vi: CAD={cad_unit} vs DT={boq_unit}")
                severity = "P1"
            if abs(delta_pct) > 5.0:
                flags.append(f"Sai lech khoi luong lon ({delta_pct:+.2f}%)")
                severity = "P1"
            elif abs(delta_pct) > tolerance_pct:
                flags.append(f"Sai lech khoi luong vuot nguong ({delta_pct:+.2f}%)")
                if severity != "P1":
                    severity = "P2"

        if severity == "P1":
            p1_count += 1
        elif severity == "P2":
            p2_count += 1

        rows.append({
            "item_code": code,
            "ma_dinh_muc": ma_dm,
            "ten_cong_tac": ten,
            "don_vi_cad": cad_unit,
            "don_vi_du_toan": boq_unit,
            "khoi_luong_du_toan": f"{boq_qty:.3f}",
            "khoi_luong_cad_tham_tra": f"{cad_qty:.3f}",
            "chenh_lech_khoi_luong": f"{delta_qty:+.3f}",
            "chenh_lech_phan_tram": f"{delta_pct:+.2f}%",
            "don_gia_vnd": f"{unit_price:.0f}",
            "gia_tri_du_toan_vnd": f"{boq_val:.0f}",
            "gia_tri_tham_tra_vnd": f"{cad_val:.0f}",
            "tang_giam_vnd": f"{delta_vnd:+.0f}",
            "muc_do": severity,
            "ghi_chu_tham_tra": "; ".join(flags) if flags else "Khop trong nguong cho phep",
        })

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "tong_so_hang_muc": len(rows),
        "so_loi_P1_nghiem_trong": p1_count,
        "so_loi_P2_can_chinh_sua": p2_count,
        "tong_gia_tri_du_toan_vnd": round(total_boq_vnd),
        "tong_gia_tri_tham_tra_vnd": round(total_cad_vnd),
        "tong_tang_giam_vnd": round(total_delta_vnd),
        "output_csv": str(out_csv),
    }
    summary_path = out_csv.with_name(out_csv.stem + ".summary.json")
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Đối soát khối lượng CAD MCP với Dự toán")
    parser.add_argument("--cad", required=True, type=Path, help="Tệp CSV bóc tách từ CAD MCP")
    parser.add_argument("--boq", required=True, type=Path, help="Tệp CSV dự toán trình thẩm tra")
    parser.add_argument("--out", required=True, type=Path, help="Tệp CSV kết quả đối soát")
    parser.add_argument("--tolerance", type=float, default=2.0, help="Ngưỡng sai số cho phép (%)")
    args = parser.parse_args()

    summary = reconcile(args.cad, args.boq, args.out, args.tolerance)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
