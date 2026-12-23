import json


def tidy_json(data: object) -> str:
    return json.dumps(data, sort_keys=True, indent=2)


import json


def dated_json(record: dict) -> str:
    return json.dumps(record, default=str)
