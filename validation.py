import json
import numpy as np
from parameters import Parameters
from physics import (
    sigma_r_minus_1, sigma_r_minus_2_literal, sound_speed, toomre_q,
    snow_line_pc, sublimation_radius_pc, eddington_luminosity_erg_s,
    eddington_ratio, isco_au
)

def close(actual, expected, rtol=0.02, atol=0.0):
    return bool(np.isclose(actual, expected, rtol=rtol, atol=atol))

def run_validation():
    p = Parameters()
    rin, rout = p.r_in, p.r_out

    cs_kms = sound_speed(p.T_K, p) / 1000
    q_inner = float(toomre_q(rin, p))
    q_outer = float(toomre_q(rout, p))
    q_outer_r2 = float(toomre_q(rout, p, profile="r^-2"))

    snow_au = snow_line_pc(p) * p.pc / p.AU
    sub_au = sublimation_radius_pc(p) * p.pc / p.AU
    ledd = eddington_luminosity_erg_s(p)
    lam = eddington_ratio(p)
    isco = {str(a): isco_au(a, p) for a in (0.0, 1.0, -1.0)}

    checks = {
        "sound_speed_350K_km_s": {
            "actual": cs_kms, "paper": 1.12, "pass": close(cs_kms, 1.12, rtol=0.01)
        },
        "Q_gas_inner": {
            "actual": q_inner, "paper": 31.0, "pass": close(q_inner, 31.0, rtol=0.02)
        },
        "Q_gas_outer": {
            "actual": q_outer, "paper": 14.0, "pass": close(q_outer, 14.0, rtol=0.03)
        },
        "snow_line_AU": {
            "actual": snow_au, "paper": 51.0, "pass": close(snow_au, 51.0, rtol=0.03)
        },
        "sublimation_radius_AU": {
            "actual": sub_au, "paper": 2.68, "pass": close(sub_au, 2.68, rtol=0.01)
        },
        "Eddington_luminosity_erg_s": {
            "actual": ledd, "paper": 5.16e44, "pass": close(ledd, 5.16e44, rtol=0.01)
        },
        "Eddington_ratio": {
            "actual": lam, "paper": 1.94e-9, "pass": close(lam, 1.94e-9, rtol=0.01)
        },
        "ISCO_Schwarzschild_AU": {
            "actual": isco["0.0"], "paper": 0.243, "pass": close(isco["0.0"], 0.243, rtol=0.01)
        },
        "ISCO_max_prograde_AU_theory": {
            "actual": isco["1.0"], "expected_from_Kerr_a_plus_1": 0.04047,
            "paper_table_value": 0.044,
            "pass": close(isco["1.0"], 0.04047, rtol=0.01)
        },
        "ISCO_max_retrograde_AU": {
            "actual": isco["-1.0"], "paper": 0.364, "pass": close(isco["-1.0"], 0.364, rtol=0.03)
        },
    }

    report = {
        "checks": checks,
        "all_checks_pass": all(item["pass"] for item in checks.values()),
        "diagnostics": {
            "Q_outer_if_literal_extra_rin_over_r_factor": q_outer_r2,
            "adopted_Q_outer_r_minus_1": q_outer,
            "surface_density_ratio_sigma_outer_to_inner_r_minus_1":
                float(sigma_r_minus_1(rout, p) / sigma_r_minus_1(rin, p)),
            "surface_density_ratio_sigma_outer_to_inner_literal_r_minus_2":
                float(sigma_r_minus_2_literal(rout, p) / sigma_r_minus_2_literal(rin, p)),
            "UV_luminosity_status":
                "Inferred from the paper's reported sublimation radius; not independently specified.",
            "ISCO_prograde_note":
                "Exact a*=+1 Kerr ISCO is 1 gravitational radius = 0.04047 AU for this mass. The manuscript table reports 0.044 AU, an approximately 8.7% discrepancy that should be checked against the calculation or rounding used in the paper."
        }
    }
    return report

if __name__ == "__main__":
    report = run_validation()
    print(json.dumps(report, indent=2))
    if not report["all_checks_pass"]:
        raise SystemExit("One or more manuscript validation checks failed.")
