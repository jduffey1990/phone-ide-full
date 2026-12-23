def parse_money(value):
    try:
        if isinstance(value, str):
            cleaned = value.replace('$', '').replace(',', '').strip()
            return float(cleaned)
        return float(value)
    except (TypeError, ValueError):
        return None
