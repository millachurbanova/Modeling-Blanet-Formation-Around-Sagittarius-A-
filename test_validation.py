from validation import run_validation

def test_all_manuscript_anchors():
    report = run_validation()
    failed = [name for name, item in report["checks"].items() if not item["pass"]]
    assert not failed, f"Manuscript validation failures: {failed}"

def test_equation_12_profile_discrepancy_is_visible():
    report = run_validation()
    d = report["diagnostics"]
    assert d["Q_outer_if_literal_extra_rin_over_r_factor"] > 50
    assert 13 < d["adopted_Q_outer_r_minus_1"] < 15
    assert "approximately 8.7% discrepancy" in d["ISCO_prograde_note"]
