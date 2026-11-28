"""Data-quality gates for forensic datasets."""

from __future__ import annotations

from collections import Counter

def analyze(rows, threshold=None):
    required = ("date", "amount")
    issues = []
    seen = Counter()
    for i, row in enumerate(rows):
        for field in required:
            if field not in row or row[field] in (None, ""):
                issues.append({"row": i, "issue": f"missing {field}"})
        try:
            float(row.get("amount", 0))
        except (TypeError, ValueError):
            issues.append({"row": i, "issue": "invalid amount"})
        key = (str(row.get("date", "")), str(row.get("amount", "")))
        seen[key] += 1
    duplicates = sum(c - 1 for c in seen.values() if c > 1)
    return {"summary": f"{len(issues)} issues", "issues": issues[:50],
            "duplicate_rows": duplicates, "rows": len(rows)}
