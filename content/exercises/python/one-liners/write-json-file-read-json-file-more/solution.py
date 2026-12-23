import json
from pathlib import Path


def write_json_file(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f)


def read_json_file(path):
    with open(path) as f:
        return json.load(f)


def write_file(path, text):
    with open(path, "w") as f:
        f.write(text)


def read_file(path):
    with open(path) as f:
        return f.read()


def read_file_lines(path):
    with open(path) as f:
        return f.read().splitlines()


def append_to_file(path, text):
    with open(path, "a") as f:
        f.write(text)


def write_file_pathlib(path, text):
    Path(path).write_text(text)


def read_file_pathlib(path):
    return Path(path).read_text()


def file_exists(path):
    return Path(path).exists()
