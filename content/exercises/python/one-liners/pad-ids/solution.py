def pad_ids(ids: list[str]) -> list[str]:
    return [id.zfill(5) for id in ids]
