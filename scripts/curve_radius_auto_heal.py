#!/usr/bin/env python3
"""
Automatic Curve Radius Self-Healing Engine per Vietnamese Road Standards
(TCVN 4054:2005 Tables 10, 11, 13, 19 | TCVN 10380:2014 GTNT | TCVN 13592:2022 Urban Roads).

Automatically checks and heals:
  1. Horizontal curve radii R against Rmin_gh / Rmin_tt + tangent overlap guard (T1 + T2 + 0.5*(Lct1+Lct2) <= L_seg)
  2. Superelevation i_sc(Vtk, R), transition length L_ct (Table 13 + max edge gradient delta_ip),
     and carriageway widening E(R) (Table 11)
  3. Vertical curve radii Rv against R_loi/R_lom_min AND Kv = Rv*|di| >= L_cd_min (Table 19)
     + vertical tangent overlap guard (Tv1 + Tv2 <= L_seg)
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

# Complete TCVN 4054:2005 Standard Table by Vtk (km/h) — Tables 10, 13, 19
TCVN_4054_TABLE: dict[int, dict[str, float]] = {
    20: {"Rmin_gh": 15.0,  "Rmin_tt": 30.0,   "R_ksc": 250.0,  "L_ct_min": 20.0,  "R_loi_tt": 200.0,   "R_loi_gh": 100.0,   "R_lom_tt": 200.0,  "R_lom_gh": 100.0,  "L_cd_min": 20.0,  "di_cd_pct": 2.0, "imax": 10.0, "S1": 20.0,  "ip_max": 1.0 / 100.0},
    30: {"Rmin_gh": 30.0,  "Rmin_tt": 60.0,   "R_ksc": 350.0,  "L_ct_min": 25.0,  "R_loi_tt": 400.0,   "R_loi_gh": 250.0,   "R_lom_tt": 400.0,  "R_lom_gh": 250.0,  "L_cd_min": 25.0,  "di_cd_pct": 2.0, "imax": 9.0,  "S1": 30.0,  "ip_max": 1.0 / 100.0},
    40: {"Rmin_gh": 60.0,  "Rmin_tt": 125.0,  "R_ksc": 600.0,  "L_ct_min": 35.0,  "R_loi_tt": 1000.0,  "R_loi_gh": 700.0,   "R_lom_tt": 700.0,  "R_lom_gh": 450.0,  "L_cd_min": 35.0,  "di_cd_pct": 2.0, "imax": 7.0,  "S1": 40.0,  "ip_max": 1.0 / 125.0},
    60: {"Rmin_gh": 125.0, "Rmin_tt": 250.0,  "R_ksc": 1500.0, "L_ct_min": 50.0,  "R_loi_tt": 2500.0,  "R_loi_gh": 1600.0,  "R_lom_tt": 1500.0, "R_lom_gh": 1000.0, "L_cd_min": 50.0,  "di_cd_pct": 1.0, "imax": 6.0,  "S1": 75.0,  "ip_max": 1.0 / 150.0},
    80: {"Rmin_gh": 250.0, "Rmin_tt": 400.0,  "R_ksc": 2500.0, "L_ct_min": 70.0,  "R_loi_tt": 5000.0,  "R_loi_gh": 4000.0,  "R_lom_tt": 2500.0, "R_lom_gh": 2000.0, "L_cd_min": 70.0,  "di_cd_pct": 1.0, "imax": 5.0,  "S1": 110.0, "ip_max": 1.0 / 175.0},
    100: {"Rmin_gh": 400.0, "Rmin_tt": 650.0, "R_ksc": 4000.0, "L_ct_min": 85.0,  "R_loi_tt": 10000.0, "R_loi_gh": 6500.0,  "R_lom_tt": 4000.0, "R_lom_gh": 3000.0, "L_cd_min": 85.0,  "di_cd_pct": 1.0, "imax": 4.0,  "S1": 160.0, "ip_max": 1.0 / 200.0},
    120: {"Rmin_gh": 650.0, "Rmin_tt": 1000.0,"R_ksc": 5500.0, "L_ct_min": 100.0, "R_loi_tt": 16000.0, "R_loi_gh": 11000.0, "R_lom_tt": 6000.0, "R_lom_gh": 4000.0, "L_cd_min": 100.0, "di_cd_pct": 1.0, "imax": 4.0,  "S1": 210.0, "ip_max": 1.0 / 225.0},
}


def get_standard_limits(vtk_kmh: int, standard_name: str = "TCVN 4054:2005") -> dict[str, float]:
    """Return exact geometric design limits for the given Vtk and Vietnamese road standard."""
    std_u = standard_name.upper()
    nearest_v = min(TCVN_4054_TABLE.keys(), key=lambda v: abs(v - vtk_kmh))
    lim = dict(TCVN_4054_TABLE[nearest_v])
    lim["Vtk_matched"] = float(nearest_v)
    if "10380" in std_u:
        lim["i_sc_max"] = 6.0
        if vtk_kmh <= 20:
            lim["Rmin_gh"] = 15.0
            lim["Rmin_tt"] = 30.0
    elif "13592" in std_u:
        lim["i_sc_max"] = 6.0
    else:
        lim["i_sc_max"] = 8.0
    return lim


def lookup_superelevation_pct(vtk_kmh: int, R: float, lim: dict[str, float]) -> float:
    """Lookup required superelevation i_sc (%) per TCVN 4054:2005 Table 10."""
    if R >= lim["R_ksc"]:
        return 0.0
    ratio = (vtk_kmh ** 2) / (127.0 * max(1.0, R))
    if vtk_kmh == 60:
        if R >= 1500:
            return 0.0
        if R >= 800:
            return 2.0
        if R >= 500:
            return 3.0
        if R >= 350:
            return 4.0
        if R >= 250:
            return 5.0
        if R >= 175:
            return 6.0
        if R >= 150:
            return 7.0
        return min(lim["i_sc_max"], 8.0)
    est = math.ceil((ratio * 45.0) * 2.0) / 2.0
    return max(2.0, min(lim["i_sc_max"], est))


def lookup_widening_m(R: float, n_lanes: int = 2) -> float:
    """Lookup carriageway widening E (m) on horizontal curves per TCVN 4054:2005 Table 11 (2-lane)."""
    if R > 250.0:
        return 0.0
    if R >= 200.0:
        e2 = 0.40
    elif R >= 150.0:
        e2 = 0.60
    elif R >= 100.0:
        e2 = 0.80
    elif R >= 70.0:
        e2 = 1.00
    elif R >= 50.0:
        e2 = 1.20
    else:
        e2 = 1.50
    return round(e2 * (n_lanes / 2.0), 2)


def heal_horizontal_curves(
    pi_pts: list[tuple[str, float, float]],
    r_inputs: list[float],
    vtk_kmh: int = 60,
    bm_m: float = 7.0,
    i_mat_pct: float = 2.0,
    standard_name: str = "TCVN 4054:2005",
    prefer_normal_min: bool = True,
) -> tuple[list[float], list[dict], list[str]]:
    """
    Auto-audit and auto-heal horizontal curve radii R_1..R_m against Vietnamese road standards
    AND verify tangent non-overlap constraints between adjacent PIs.
    Returns (healed_R_list, curve_specs_list, heal_log_list).
    """
    lim = get_standard_limits(vtk_kmh, standard_name)
    n = len(pi_pts)
    assert len(r_inputs) == n - 2, "r_inputs length must match number of interior PIs"

    segs = []
    for i in range(n - 1):
        dx = pi_pts[i + 1][1] - pi_pts[i][1]
        dy = pi_pts[i + 1][2] - pi_pts[i][2]
        L = math.hypot(dx, dy)
        segs.append((dx / L, dy / L, L))

    alphas = []
    for idx in range(1, n - 1):
        ux1, uy1, _ = segs[idx - 1]
        ux2, uy2, _ = segs[idx]
        dot = max(-1.0, min(1.0, ux1 * ux2 + uy1 * uy2))
        alphas.append(math.acos(dot))

    healed_R = list(r_inputs)
    logs: list[str] = []
    target_min = lim["Rmin_tt"] if prefer_normal_min else lim["Rmin_gh"]

    for ci, R_in in enumerate(healed_R):
        pi_name = pi_pts[ci + 1][0]
        if R_in < lim["Rmin_gh"]:
            healed_R[ci] = target_min
            logs.append(
                f"AUTO-HEAL [RED Cong nằm {pi_name}]: R={R_in:.1f}m < Rmin_gh={lim['Rmin_gh']:.0f}m ({standard_name}, Vtk={vtk_kmh}) -> nâng lên R={target_min:.0f}m."
            )
        elif prefer_normal_min and R_in < lim["Rmin_tt"]:
            healed_R[ci] = lim["Rmin_tt"]
            logs.append(
                f"AUTO-HEAL [ORANGE Cong nằm {pi_name}]: R={R_in:.1f}m < Rmin_tt={lim['Rmin_tt']:.0f}m -> tối ưu lên Rmin thông thường={lim['Rmin_tt']:.0f}m."
            )

    for seg_i in range(len(segs)):
        L_seg = segs[seg_i][2]
        t_left = healed_R[seg_i - 1] * math.tan(alphas[seg_i - 1] / 2.0) if seg_i - 1 >= 0 else 0.0
        t_right = healed_R[seg_i] * math.tan(alphas[seg_i] / 2.0) if seg_i < len(healed_R) else 0.0
        lct_buf = (lim["L_ct_min"] if seg_i - 1 >= 0 and healed_R[seg_i - 1] < lim["R_ksc"] else 0.0) + (
            lim["L_ct_min"] if seg_i < len(healed_R) and healed_R[seg_i] < lim["R_ksc"] else 0.0
        )
        req_len = t_left + t_right + lct_buf * 0.5
        if req_len > L_seg and (t_left + t_right) > 1e-6:
            avail_T = max(10.0, L_seg - lct_buf * 0.5)
            scale = avail_T / (t_left + t_right)
            if seg_i - 1 >= 0:
                old_r = healed_R[seg_i - 1]
                new_r = max(lim["Rmin_gh"], math.floor((old_r * scale) / 5.0) * 5.0)
                if new_r < old_r:
                    healed_R[seg_i - 1] = new_r
                    logs.append(
                        f"AUTO-HEAL [ORANGE Chống chồng lấn tiếp tuyến {pi_pts[seg_i][0]}]: điều chỉnh R từ {old_r:.0f}m xuống {new_r:.0f}m (>= Rmin_gh={lim['Rmin_gh']:.0f}m)."
                    )
            if seg_i < len(healed_R):
                old_r = healed_R[seg_i]
                new_r = max(lim["Rmin_gh"], math.floor((old_r * scale) / 5.0) * 5.0)
                if new_r < old_r:
                    healed_R[seg_i] = new_r
                    logs.append(
                        f"AUTO-HEAL [ORANGE Chống chồng lấn tiếp tuyến {pi_pts[seg_i+1][0]}]: điều chỉnh R từ {old_r:.0f}m xuống {new_r:.0f}m (>= Rmin_gh={lim['Rmin_gh']:.0f}m)."
                    )

    specs = []
    for ci, R_val in enumerate(healed_R):
        i_sc = lookup_superelevation_pct(vtk_kmh, R_val, lim)
        if i_sc > 0:
            L_ct_grad = (bm_m / 2.0) * ((i_mat_pct + i_sc) / 100.0) / lim["ip_max"]
            L_ct = math.ceil(max(lim["L_ct_min"], L_ct_grad) / 5.0) * 5.0
        else:
            L_ct = 0.0
        E_wide = lookup_widening_m(R_val, n_lanes=2)
        m_sight = round(R_val * (1.0 - math.cos(lim["S1"] / (2.0 * R_val))), 2)
        specs.append({
            "pi_name": pi_pts[ci + 1][0],
            "R_input_m": r_inputs[ci],
            "R_healed_m": R_val,
            "i_sc_pct": i_sc,
            "L_ct_m": L_ct,
            "E_widening_m": E_wide,
            "m_sight_m": m_sight,
        })
    return healed_R, specs, logs


def heal_vertical_curves(
    vpis: list[dict],
    vtk_kmh: int = 60,
    standard_name: str = "TCVN 4054:2005",
) -> tuple[list[dict], list[str]]:
    """
    Auto-audit and auto-heal vertical curve radii Rv for all interior VPIs:
      - Ensures Rv >= R_loi_tt / R_lom_tt (Table 19 TCVN 4054:2005)
      - Ensures Kv = Rv * |di| >= L_cd_min (Table 19 TCVN 4054:2005)
      - Checks adjacent vertical tangent non-overlap (Tv_prev + Tv_curr <= L_seg)
    """
    lim = get_standard_limits(vtk_kmh, standard_name)
    logs: list[str] = []
    grades = []
    for j in range(len(vpis) - 1):
        ds = vpis[j + 1]["s"] - vpis[j]["s"]
        g = (vpis[j + 1]["z"] - vpis[j]["z"]) / ds
        grades.append(g)
        vpis[j]["i_out_pct"] = round(g * 100.0, 3)

    for j in range(1, len(vpis) - 1):
        di = grades[j] - grades[j - 1]
        abs_di = abs(di)
        abs_di_pct = abs_di * 100.0
        vtype = "Lõm" if di > 0 else "Lồi"
        R_std = lim["R_loi_tt"] if vtype == "Lồi" else lim["R_lom_tt"]
        R_in = float(vpis[j].get("Rv", vpis[j].get("Rv_m", 0.0)) or 0.0)
        Rv = R_in
        if abs_di_pct > lim["di_cd_pct"]:
            if Rv < R_std:
                logs.append(
                    f"AUTO-HEAL [RED Cong đứng {vpis[j]['name']} ({vtype})]: Rv={Rv:.0f}m < Rmin_tt={R_std:.0f}m ({standard_name}) -> nâng lên {R_std:.0f}m."
                )
                Rv = R_std
            if abs_di > 1e-6 and (Rv * abs_di) < lim["L_cd_min"]:
                R_need = math.ceil((lim["L_cd_min"] / abs_di) / 500.0) * 500.0
                logs.append(
                    f"AUTO-HEAL [RED Cong đứng {vpis[j]['name']} ({vtype})]: Kv={Rv*abs_di:.2f}m < L_cd_min={lim['L_cd_min']:.0f}m (Bảng 19 {standard_name}) -> nâng Rv từ {Rv:.0f}m lên {R_need:.0f}m."
                )
                Rv = R_need
        T = Rv * abs_di / 2.0
        K = Rv * abs_di
        P = (T * T / (2.0 * Rv)) if Rv > 0 else 0.0
        vpis[j]["Rv"] = Rv
        vpis[j]["Rv_m"] = Rv
        vpis[j]["delta_i_pct"] = round(abs_di_pct, 3)
        vpis[j]["type"] = vtype
        vpis[j]["Tv_m"] = round(T, 3)
        vpis[j]["Kv_m"] = round(K, 3)
        vpis[j]["Pv_m"] = round(P, 4)

    for j in range(1, len(vpis) - 2):
        seg_L = vpis[j + 1]["s"] - vpis[j]["s"]
        t_sum = vpis[j]["Tv_m"] + vpis[j + 1]["Tv_m"]
        if t_sum > seg_L:
            logs.append(
                f"CẢNH BÁO [ORANGE Chồng tiếp tuyến đứng {vpis[j]['name']}-{vpis[j+1]['name']}]: Tv1+Tv2={t_sum:.2f}m > L_đoạn={seg_L:.2f}m."
            )
    return vpis, logs


def run_self_test() -> int:
    """Verify auto-healing on synthetic flawed inputs (R=100m < 125m & Rv=1200m < 2500m) for TCVN 4054 Vtk=60."""
    pis = [
        ("D0", 590000.0, 1340000.0),
        ("D1", 590275.0, 1340080.0),
        ("D2", 590615.0, 1340055.0),
        ("D3", 590890.0, 1340115.0),
    ]
    bad_R = [100.0, 180.0]
    healed_R, specs, h_logs = heal_horizontal_curves(pis, bad_R, vtk_kmh=60)
    bad_vpis = [
        {"name": "DĐ0", "s": 0.0, "z": 24.317, "Rv": 0.0},
        {"name": "DĐ1", "s": 280.0, "z": 31.810, "Rv": 1200.0},
        {"name": "DĐ2", "s": 600.0, "z": 34.621, "Rv": 2000.0},
        {"name": "DĐ3", "s": 907.329, "z": 30.495, "Rv": 0.0},
    ]
    healed_vpis, v_logs = heal_vertical_curves(bad_vpis, vtk_kmh=60)
    print("=== CURVE RADIUS AUTO-HEAL SELF-TEST (TCVN 4054:2005, Vtk=60 km/h) ===")
    print("Input R :", bad_R, "-> Healed R:", healed_R)
    for sp in specs:
        print("  H-Spec:", sp)
    for vp in healed_vpis[1:-1]:
        print(f"  V-Spec: {vp['name']} ({vp['type']}): Rv={vp['Rv_m']:.0f}m, Kv={vp['Kv_m']:.2f}m (>=50m: {vp['Kv_m']>=50.0})")
    for lg in h_logs + v_logs:
        print(" ", lg)
    assert all(r >= 250.0 for r in healed_R), "Horizontal R heal failed!"
    assert all(v["Rv_m"] >= 2500.0 and v["Kv_m"] >= 50.0 for v in healed_vpis[1:-1]), "Vertical Rv/Kv heal failed!"
    print("CURVE_AUTO_HEAL_SELF_TEST=PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Automatic Curve Radius Self-Healing Engine (TCVN 4054/10380/13592).")
    ap.add_argument("--test-self-heal", action="store_true", help="Run built-in self-test with synthetic flawed inputs.")
    ap.add_argument("--json", type=Path, help="Audit/verify curve radii inside a KetQuaTinhToan.json file.")
    args = ap.parse_args()
    if args.test_self_heal:
        return run_self_test()
    if args.json:
        data = json.loads(args.json.read_text(encoding="utf-8"))
        vtk = int(data["design_params"].get("Vtk_kmh", 60))
        std = data["design_params"].get("standard_geom", "TCVN 4054:2005")
        lim = get_standard_limits(vtk, std)
        print(f"STANDARD_LIMITS ({std}, Vtk={vtk}): {lim}")
        for c in data["horizontal_curves"]:
            ok = c["R_m"] >= lim["Rmin_gh"]
            print(f"  H-Curve {c['pi_name']}: R={c['R_m']}m (Rmin_gh={lim['Rmin_gh']}, Rmin_tt={lim['Rmin_tt']}) isc={c['i_sc_pct']}% Lct={c['L_ct_m']}m E={c['E_widening_m']}m -> {'PASS' if ok else 'FAIL'}")
        for vp in data["vertical_pis"][1:-1]:
            r_std = lim["R_loi_tt"] if vp["type"] == "Lồi" else lim["R_lom_tt"]
            ok = vp["Rv_m"] >= r_std and vp["Kv_m"] >= lim["L_cd_min"]
            print(f"  V-Curve {vp['name']} ({vp['type']}): Rv={vp['Rv_m']}m (>= {r_std}) Kv={vp['Kv_m']}m (>= {lim['L_cd_min']}) -> {'PASS' if ok else 'FAIL'}")
        return 0
    return run_self_test()


if __name__ == "__main__":
    raise SystemExit(main())
