def coalesce(changes: list[dict[str, str]]) -> list[dict[str, str]]:
    return list({change["id"]: change for change in changes}.values())
