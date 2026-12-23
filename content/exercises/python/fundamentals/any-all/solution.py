def validate(rows):
    no_negatives = all(r["qty"] >= 0 for r in rows)
    has_positive = any(r["qty"] > 0 for r in rows)
    return no_negatives and has_positive
