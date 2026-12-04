"""
Công cụ kiểm tra chất lượng dữ liệu điểm đo Khảo sát địa hình (VN-2000 / Hòn Dấu):
- Phát hiện điểm trùng tọa độ (X, Y) nhưng khác cao độ Z
- Phát hiện điểm đột biến cao độ (outlier theo ngưỡng độ lệch chuẩn)
- Tính diện tích bao (ha) và mật độ điểm đo (điểm/ha) cho bình đồ tỷ lệ 1:500 / 1:1000 / 1:2000
- Xuất báo cáo JSON để Gemini kiểm duyệt trước khi đưa vào AutoCAD 2024 CAD MCP.
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from pathlib import Path


def validate_survey(csv_path: Path, out_json: Path, dup_tol_m: float = 0.05, z_sigma: float = 3.0) -> dict:
    points = []
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            points.append({
                "id": row["point_id"].strip(),
                "x": float(row["X_vn2000"]),
                "y": float(row["Y_vn2000"]),
                "z": float(row["Z_hondau"]),
                "code": row.get("code", "").strip(),
            })

    if not points:
        raise ValueError("Tệp điểm đo rỗng.")

    xs = [p["x"] for p in points]
    ys = [p["y"] for p in points]
    zs = [p["z"] for p in points]

    bbox_area_m2 = max((max(xs) - min(xs)) * (max(ys) - min(ys)), 1.0)
    bbox_area_ha = bbox_area_m2 / 10000.0
    density_per_ha = len(points) / bbox_area_ha

    mean_z = statistics.mean(zs)
    stdev_z = statistics.pstdev(zs) if len(zs) > 1 else 0.0

    duplicates = []
    seen = []
    for p in points:
        for q in seen:
            if abs(p["x"] - q["x"]) <= dup_tol_m and abs(p["y"] - q["y"]) <= dup_tol_m:
                duplicates.append({
                    "point_a": q["id"],
                    "point_b": p["id"],
                    "delta_z_m": round(p["z"] - q["z"], 3),
                })
        seen.append(p)

    outliers = []
    if stdev_z > 0:
        for p in points:
            score = abs(p["z"] - mean_z) / stdev_z
            if score >= z_sigma:
                outliers.append({
                    "point_id": p["id"],
                    "z_hondau": p["z"],
                    "z_score": round(score, 2),
                    "code": p["code"],
                })

    report = {
        "tong_so_diem": len(points),
        "pham_vi_X_vn2000": [round(min(xs), 3), round(max(xs), 3)],
        "pham_vi_Y_vn2000": [round(min(ys), 3), round(max(ys), 3)],
        "pham_vi_Z_hondau_m": [round(min(zs), 3), round(max(zs), 3)],
        "dien_tich_bao_ha": round(bbox_area_ha, 3),
        "mat_do_diem_tren_ha": round(density_per_ha, 1),
        "so_cap_diem_trung_toa_do": len(duplicates),
        "chi_tiet_diem_trung": duplicates,
        "so_diem_dot_bien_cao_do": len(outliers),
        "chi_tiet_diem_dot_bien": outliers,
        "ket_luan_qa": "CAN_RA_SOAT" if (duplicates or outliers) else "DAT_KIEM_TRA_SO_BO",
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Kiểm tra dữ liệu điểm đo khảo sát địa hình VN-2000")
    parser.add_argument("--input", required=True, type=Path, help="Tệp CSV điểm đo (point_id,X_vn2000,Y_vn2000,Z_hondau,code)")
    parser.add_argument("--out", required=True, type=Path, help="Tệp JSON báo cáo kiểm tra")
    parser.add_argument("--z-sigma", type=float, default=2.5, help="Ngưỡng độ lệch chuẩn phát hiện đột biến cao độ")
    args = parser.parse_args()

    report = validate_survey(args.input, args.out, z_sigma=args.z_sigma)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
