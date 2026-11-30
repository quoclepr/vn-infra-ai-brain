#!/usr/bin/env python3
"""
Reusable Engineering Auto-Audit Gate for Vietnamese Road Projects
(VN-INFRA-CONSULTING Standard — TCVN 4054:2005, TCCS 38:2022/TCĐBVN, QCVN 41:2024/BGTVT, Luật XD 135/2025).

Verifies 6 engineering & 3-way consistency layers:
  1. Horizontal geometry (Rmin, superelevation, transition Lct, widening E, tangent gap)
  2. Vertical geometry (imax, drainage min grade, vertical curves Rv & Kv >= L_cd_min)
  3. Per-stake cross-section rules (2-stage superelevation without crown kink Mục 5.4.4,
     low-fill side ditch facing rising slope Mục 8.2)
  4. Flexible pavement 3-temperature check (30°C / 60°C / 15°C & Burmister x1.065)
  5. Earthwork average-end-area check V=(A1+A2)/2*L & pavement width sync
  6. Optional Excel BOQ formula audit (no #REF!/errors, no AB.25123 subgrade double-count,
     no expired pre-01/07/2026 cost regulations such as NĐ 10/2021 & TT 11-13/2021)

Returns exit code 0 ONLY when RED_ERRORS == 0 and ORANGE_ERRORS == 0.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def run_audit(json_path: Path, boq_path: Path | None = None) -> tuple[list[str], list[str], list[str]]:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    p = data["design_params"]
    s = data["summary"]
    curves = data["horizontal_curves"]
    vpis = data["vertical_pis"]
    vols = data["volumes"]
    pave = data["pavement_check"]

    red: list[str] = []
    orange: list[str] = []
    yellow: list[str] = []

    Vtk = p.get("Vtk_kmh", 60)
    Rmin_gh = p.get("Rmin_m", 125.0)
    R_ksc = p.get("R_ksc_m", 1500.0 if Vtk >= 60 else 600.0)
    L_cd_min = p.get("L_cd_min_m", 50.0 if Vtk >= 60 else 35.0)
    imax = p.get("imax_pct", 6.0)
    di_cd_pct = 1.0 if Vtk >= 60 else 2.0

    # 1. Horizontal alignment: Rmin, superelevation, transition, widening
    for c in curves:
        R = c["R_m"]
        if R < Rmin_gh:
            red.append(f"[Bình đồ] {c['pi_name']}: R={R}m < Rmin={Rmin_gh}m (TCVN 4054:2005).")
        if R < R_ksc:
            lct_req = 50.0 if Vtk >= 60 else 35.0
            if c.get("i_sc_pct", 0.0) <= 0.0 or c.get("L_ct_m", 0.0) < lct_req:
                red.append(f"[Bình đồ] {c['pi_name']}: R={R}m < R_ksc={R_ksc}m nhưng thiếu siêu cao/Lct>={lct_req:.0f}m.")
        if R <= 250.0 and c.get("E_widening_m", 0.0) < 0.40:
            red.append(f"[Bình đồ] {c['pi_name']}: R={R}m <= 250m nhưng thiếu mở rộng E>=0,40m (Bảng 11 TCVN 4054).")
    if len(curves) >= 2:
        tan_gap = curves[1]["s_TD"] - curves[0]["s_TC"]
        req_gap = curves[0].get("L_ct_m", 0.0) + curves[1].get("L_ct_m", 0.0)
        if tan_gap < req_gap:
            red.append(f"[Bình đồ] Đoạn thẳng xen giữa {tan_gap:.2f}m < tổng 2*Lct={req_gap:.2f}m.")

    # 2. Vertical alignment: grades & vertical curves (Rv & Kv >= L_cd_min)
    grades = []
    for i in range(len(vpis) - 1):
        ds = vpis[i + 1]["s"] - vpis[i]["s"]
        g = (vpis[i + 1]["z"] - vpis[i]["z"]) / ds * 100.0
        grades.append(g)
        if abs(g) > imax:
            red.append(f"[Trắc dọc] Đoạn {vpis[i]['name']}->{vpis[i+1]['name']}: |i|={abs(g):.3f}% > imax={imax}%.")
        if abs(g) < 0.5:
            orange.append(f"[Trắc dọc] Đoạn {vpis[i]['name']}->{vpis[i+1]['name']}: |i|={abs(g):.3f}% < 0,5% (lưu ý thoát nước rãnh).")
    for i in range(1, len(vpis) - 1):
        vp = vpis[i]
        di = abs(grades[i] - grades[i - 1]) / 100.0
        Rv = vp.get("Rv_m", 0.0)
        Kv = Rv * di
        if Vtk >= 60:
            R_std = 2500.0 if vp.get("type") == "Lồi" else 1500.0
        else:
            R_std = 1000.0 if vp.get("type") == "Lồi" else 700.0
        if di * 100.0 > di_cd_pct:
            if Rv < R_std:
                red.append(f"[Trắc dọc] {vp['name']}: Rv={Rv:.0f}m < Rmin_tt={R_std:.0f}m (Bảng 19 TCVN 4054).")
            if Kv < L_cd_min:
                red.append(f"[Trắc dọc] {vp['name']}: Kv={Kv:.2f}m < L_cd_min={L_cd_min:.0f}m (Bảng 19 TCVN 4054).")

    # 3. Per-stake Cross-Section Audit: 2-stage superelevation (Mục 5.4.4) & low-fill side ditch (Mục 8.2)
    for st in data.get("stakes", []):
        k_sc = st.get("k_sc", 0.0)
        il, ir = st.get("i_mat_l_pct", -2.0), st.get("i_mat_r_pct", -2.0)
        if k_sc > 0.0 and (il > 2.01 or ir > 2.01):
            if abs(abs(il) - abs(ir)) > 0.05:
                red.append(
                    f"[Trắc ngang {st['name']} (s={st['s_m']}m)] Quay siêu cao gãy tại tim: i_trái={il}% vs i_phải={ir}% (vi phạm quay 2 giai đoạn Mục 5.4.4 TCVN 4054:2005)."
                )
        offs = st.get("cs_offsets", [])
        zs = st.get("cs_z_tn", [])
        if offs and zs:
            def _ig(xv: float) -> float:
                if xv <= offs[0]:
                    return zs[0]
                if xv >= offs[-1]:
                    return zs[-1]
                for jj in range(len(offs) - 1):
                    if offs[jj] <= xv <= offs[jj + 1]:
                        return zs[jj] + (xv - offs[jj]) / (offs[jj + 1] - offs[jj]) * (zs[jj + 1] - zs[jj])
                return zs[-1]

            for side_lbl, x_v, z_v, has_ditch, sgn in [
                ("Trái", -(st.get("bm_l_m", 3.5) + 1.0), st.get("z_vai_l", st["z_tk"]), st.get("left_cut", False), -1.0),
                ("Phải", +(st.get("bm_r_m", 3.5) + 1.0), st.get("z_vai_r", st["z_tk"]), st.get("right_cut", False), +1.0),
            ]:
                gv = _ig(x_v)
                g3 = _ig(x_v + sgn * 3.0)
                if (not has_ditch) and (z_v - gv < 0.60) and (g3 > gv + 0.05):
                    red.append(
                        f"[Trắc ngang {st['name']} (s={st['s_m']}m)] Bên {side_lbl} đắp thấp ({z_v-gv:.2f}m < 0,60m) gặp sườn tự nhiên dốc lên nhưng thiếu rãnh biên thoát nước (Mục 8.2 TCVN 4054:2005)."
                    )

    # 4. Pavement 3-condition check (TCCS 38:2022)
    c1, c2, c3 = pave["cond1_deflection_30C"], pave["cond2_shear_60C"], pave["cond3_tensile_15C"]
    if c1["E_ch_MPa"] < c1["E_req_MPa"]:
        red.append(f"[Áo đường ĐK1 30°C] E_ch={c1['E_ch_MPa']} < E_req={c1['E_req_MPa']} MPa.")
    if c2["tau_total_MPa"] > c2["tau_allow_MPa"]:
        red.append(f"[Áo đường ĐK2 60°C] tau={c2['tau_total_MPa']} > tau_allow={c2['tau_allow_MPa']} MPa.")
    if abs(round(c3["sigma_raw_MPa"] * 1.065, 3) - c3["sigma_ku_MPa"]) > 0.002 or c3["sigma_ku_MPa"] > c3["sigma_allow_MPa"]:
        red.append(f"[Áo đường ĐK3 15°C] Burmister x1,065 không đạt: sigma_ku={c3['sigma_ku_MPa']} vs {c3['sigma_allow_MPa']} MPa.")

    # 5. Earthwork & 3-Way Pavement Width Sync
    sum_dao = sum((v["A_dao_1"] + v["A_dao_2"]) / 2.0 * v["L_m"] for v in vols)
    sum_dap = sum((v["A_dap_1"] + v["A_dap_2"]) / 2.0 * v["L_m"] for v in vols)
    if abs(sum_dao - s["V_dao_nen_m3"]) > 0.05:
        red.append(f"[Khối lượng] Lệch tổng V_đào: tính lại {sum_dao:.2f} vs summary {s['V_dao_nen_m3']:.2f} m³.")
    if abs(sum_dap - s["V_dap_nen_m3"]) > 0.05:
        red.append(f"[Khối lượng] Lệch tổng V_đắp: tính lại {sum_dap:.2f} vs summary {s['V_dap_nen_m3']:.2f} m³.")

    expected_a_btn = sum((v.get("w_khuon_1", 8.0) + v.get("w_khuon_2", 8.0)) / 2.0 * v["L_m"] for v in vols)
    if abs(s["A_mat_duong_BTN_m2"] - expected_a_btn) > 1.0:
        orange.append(f"[Đồng bộ 3 chiều] A_BTN={s['A_mat_duong_BTN_m2']:.2f} m² chưa khớp diện tích mặt+lề GC+mở rộng={expected_a_btn:.2f} m².")

    if s["V_dao_nen_m3"] - s["V_dap_nen_m3"] > 100.0 and s.get("V_dat_do_thai_m3", 0.0) <= 0.0:
        orange.append("[Đồng bộ 3 chiều] Thừa đất đào > 100 m³ nhưng chưa tách khối lượng vận chuyển đổ thải.")

    if s["V_dao_nen_m3"] > 1.8 * max(1.0, s["V_dap_nen_m3"]):
        yellow.append(
            f"[Tối ưu đường đỏ] Tỷ lệ V_đào/V_đắp = {s['V_dao_nen_m3']/max(1.0,s['V_dap_nen_m3']):.2f}x (thừa {s['V_dao_nen_m3']-s['V_dap_nen_m3']:.1f} m³)."
        )

    # 6. Optional Excel BOQ Formula, Subgrade Double-Count & 2026 Law Audit
    if boq_path and boq_path.exists():
        import openpyxl  # Lazy import so pure-JSON audits need stdlib only

        wb = openpyxl.load_workbook(boq_path, data_only=False)
        for sn in wb.sheetnames:
            ws = wb[sn]
            for r in range(1, ws.max_row + 1):
                for c_i in range(1, ws.max_column + 1):
                    val = ws.cell(r, c_i).value
                    if isinstance(val, str) and any(e in val for e in ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A")):
                        red.append(f"[Excel BOQ] Lỗi công thức {val} tại {sn}!R{r}C{c_i}.")
        if "02_BOQ_DuToan_XayLap" in wb.sheetnames:
            ws2 = wb["02_BOQ_DuToan_XayLap"]
            text_blob = " ".join(str(ws2.cell(r, 3).value or "") for r in range(5, ws2.max_row + 1)).lower()
            for kw, label in [
                ("đổ thải", "Vận chuyển đất đổ thải"),
                ("thấm bám", "Tưới nhựa thấm bám"),
                ("dính bám", "Tưới nhựa dính bám"),
            ]:
                if kw not in text_blob:
                    orange.append(f"[Excel BOQ] Thiếu hạng mục '{label}' trên Sheet 02.")
            for r in range(5, ws2.max_row + 1):
                desc = str(ws2.cell(r, 3).value or "").lower()
                code = str(ws2.cell(r, 2).value or "").upper()
                if "đào khuôn áo đường" in desc and "đào nền đường" not in desc:
                    red.append(f"[Excel BOQ] Tính trùng khối lượng Đào khuôn áo đường ({code}) tại Sheet 02 dòng {r} khi V_đào đã trừ chiều dày kết cấu h_kc.")
                if "rãnh biên" in desc:
                    qty = ws2.cell(r, 5).value
                    if not (isinstance(qty, str) and qty.startswith("=")):
                        orange.append(f"[Excel BOQ] Khối lượng rãnh biên tại E{r} đang nhập cứng ({qty}), chưa liên kết công thức.")
        for sn in ("03_TongHop_ChiPhi", "THKP", "TONG MUC DAU TU", "Can cu du toan"):
            if sn in wb.sheetnames:
                ws_law = wb[sn]
                s_blob = " ".join(str(ws_law.cell(r, c).value or "") for r in range(1, ws_law.max_row + 1) for c in range(1, ws_law.max_column + 1))
                for exp_law in ("TT 11/2021", "TT 12/2021", "TT 13/2021", "11/2021/TT-BXD", "12/2021/TT-BXD", "13/2021/TT-BXD", "NĐ 10/2021", "10/2021/NĐ-CP"):
                    if exp_law in s_blob:
                        red.append(f"[Pháp lý Dự toán] Sheet '{sn}' còn dẫn chiếu văn bản đã hết hiệu lực từ 01/07/2026: '{exp_law}' (thay bằng NĐ 206/2026 & TT 36–38/2026/TT-BXD).")

    return red, orange, yellow


def main() -> int:
    ap = argparse.ArgumentParser(description="Auto-Audit Road Design & 3-Way BOQ Sync (VN-INFRA-CONSULTING).")
    ap.add_argument("--json", type=Path, required=True, help="Đường dẫn file KetQuaTinhToan.json cần kiểm toán.")
    ap.add_argument("--boq", type=Path, default=None, help="Tùy chọn: đường dẫn file Excel BOQ/Dự toán (.xlsx).")
    args = ap.parse_args()

    red, orange, yellow = run_audit(args.json, args.boq)
    print(f"AUDIT_SUMMARY | RED={len(red)} | ORANGE={len(orange)} | YELLOW={len(yellow)}")
    for msg in red:
        print("  [RED]   ", msg)
    for msg in orange:
        print("  [ORANGE]", msg)
    for msg in yellow:
        print("  [YELLOW]", msg)

    if red or orange:
        print("AUDIT_STATUS=FAIL_AUTO_HEAL_REQUIRED")
        return 2
    print("AUDIT_STATUS=PASS_ZERO_RED_ORANGE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
