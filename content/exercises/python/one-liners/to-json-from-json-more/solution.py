import json


def to_json(obj):
    return json.dumps(obj)


def from_json(s):
    return json.loads(s)


def pretty_json(obj):
    return json.dumps(obj, indent=2, sort_keys=True)
