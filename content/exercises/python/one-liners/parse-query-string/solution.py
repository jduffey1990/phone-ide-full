def parse_query(qs: str) -> dict:
    return {k: v for k, _, v in (p.partition("=") for p in qs.split("&")) if k}
