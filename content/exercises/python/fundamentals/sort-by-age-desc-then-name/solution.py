def sort_by_age_desc_then_name(people):
    return sorted(people, key=lambda p: (-p["age"], p["name"]))
