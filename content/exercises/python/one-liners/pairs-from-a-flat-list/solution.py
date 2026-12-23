def as_dict(flat: list) -> dict:
    return dict(zip(it := iter(flat), it))
