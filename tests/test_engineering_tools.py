import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import auto_audit_heal_alignment as audit_mod
import curve_radius_auto_heal as curve_mod


def _valid_synthetic_design() -> dict:
    return {
        "design_params": {
            "Vtk_kmh": 60,
            "Rmin_m": 125.0,
            "R_ksc_m": 1500.0,
            "L_cd_min_m": 50.0,
            "imax_pct": 6.0,
            "standard_geom": "TCVN 4054:2005",
        },
        "horizontal_curves": [
            {"pi_name": "D1", "R_m": 250.0, "i_sc_pct": 5.0, "L_ct_m": 50.0, "E_widening_m": 0.40, "s_TD": 150.0, "s_TC": 250.0},
            {"pi_name": "D2", "R_m": 300.0, "i_sc_pct": 4.0, "L_ct_m": 50.0, "E_widening_m": 0.0, "s_TD": 420.0, "s_TC": 520.0},
        ],
        "vertical_pis": [
            {"name": "DD0", "s": 0.0, "z": 20.0, "Rv_m": 0.0},
            {"name": "DD1", "s": 300.0, "z": 26.0, "Rv_m": 3000.0, "type": "Lồi"},
            {"name": "DD2", "s": 600.0, "z": 22.0, "Rv_m": 0.0},
        ],
        "stakes": [
            {
                "name": "C10",
                "s_m": 200.0,
                "k_sc": 1.0,
                "i_mat_l_pct": 5.0,
                "i_mat_r_pct": -5.0,
                "bm_l_m": 3.5,
                "bm_r_m": 3.5,
                "z_tk": 24.0,
                "z_vai_l": 24.5,
                "z_vai_r": 24.5,
                "left_cut": True,
                "right_cut": True,
                "cs_offsets": [-10.0, -4.5, 0.0, 4.5, 10.0],
                "cs_z_tn": [24.8, 24.2, 24.0, 24.2, 24.8],
            }
        ],
        "pavement_check": {
            "cond1_deflection_30C": {"E_ch_MPa": 165.0, "E_req_MPa": 155.0},
            "cond2_shear_60C": {"tau_total_MPa": 0.025, "tau_allow_MPa": 0.032},
            "cond3_tensile_15C": {"sigma_raw_MPa": 1.20, "sigma_ku_MPa": 1.278, "sigma_allow_MPa": 1.65},
        },
        "volumes": [
            {"L_m": 100.0, "A_dao_1": 3.0, "A_dao_2": 5.0, "A_dap_1": 4.0, "A_dap_2": 4.0, "w_khuon_1": 8.0, "w_khuon_2": 8.0}
        ],
        "summary": {
            "V_dao_nen_m3": 400.0,
            "V_dap_nen_m3": 400.0,
            "A_mat_duong_BTN_m2": 800.0,
            "V_dat_do_thai_m3": 0.0,
        },
    }


class EngineeringToolsTests(unittest.TestCase):
    def test_curve_radius_self_heal_fixes_horizontal_and_vertical(self) -> None:
        pis = [
            ("D0", 590000.0, 1340000.0),
            ("D1", 590275.0, 1340080.0),
            ("D2", 590615.0, 1340055.0),
            ("D3", 590890.0, 1340115.0),
        ]
        healed_R, specs, logs = curve_mod.heal_horizontal_curves(pis, [100.0, 180.0], vtk_kmh=60)
        self.assertTrue(all(r >= 250.0 for r in healed_R))
        self.assertTrue(all(sp["L_ct_m"] >= 50.0 for sp in specs))
        self.assertGreaterEqual(len(logs), 2)

        vpis = [
            {"name": "DD0", "s": 0.0, "z": 24.0, "Rv": 0.0},
            {"name": "DD1", "s": 280.0, "z": 31.5, "Rv": 1200.0},
            {"name": "DD2", "s": 600.0, "z": 34.5, "Rv": 2000.0},
            {"name": "DD3", "s": 900.0, "z": 30.0, "Rv": 0.0},
        ]
        healed_vpis, v_logs = curve_mod.heal_vertical_curves(vpis, vtk_kmh=60)
        for vp in healed_vpis[1:-1]:
            self.assertGreaterEqual(vp["Rv_m"], 2500.0)
            self.assertGreaterEqual(vp["Kv_m"], 50.0)
        self.assertGreaterEqual(len(v_logs), 2)

    def test_alignment_audit_passes_clean_synthetic_design(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            jp = Path(td) / "clean.json"
            jp.write_text(json.dumps(_valid_synthetic_design(), ensure_ascii=False), encoding="utf-8")
            red, orange, _ = audit_mod.run_audit(jp)
            self.assertEqual(red, [])
            self.assertEqual(orange, [])

    def test_alignment_audit_catches_crown_kink_low_fill_and_burmister(self) -> None:
        bad = _valid_synthetic_design()
        bad["stakes"][0]["i_mat_l_pct"] = 5.0
        bad["stakes"][0]["i_mat_r_pct"] = -2.0
        bad["stakes"][0]["right_cut"] = False
        bad["pavement_check"]["cond3_tensile_15C"]["sigma_ku_MPa"] = 1.20
        with tempfile.TemporaryDirectory() as td:
            jp = Path(td) / "bad.json"
            jp.write_text(json.dumps(bad, ensure_ascii=False), encoding="utf-8")
            red, _, _ = audit_mod.run_audit(jp)
            joined = "\n".join(red)
            self.assertIn("5.4.4", joined)
            self.assertIn("8.2", joined)
            self.assertIn("1,065", joined)


if __name__ == "__main__":
    unittest.main()
