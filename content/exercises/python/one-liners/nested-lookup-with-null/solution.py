def city_of(user: dict):
    return (user.get("address") or {}).get("city")
