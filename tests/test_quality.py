from finforensic_data_quality.quality import analyze

def test_missing_field():
    out = analyze([{"amount": 1}])
    assert any(i["issue"] == "missing date" for i in out["issues"])

def test_duplicate_count():
    rows = [{"date": "2026-01-01", "amount": 1}] * 2
    assert analyze(rows)["duplicate_rows"] == 1
