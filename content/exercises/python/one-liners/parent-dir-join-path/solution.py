from pathlib import Path


def parent_dir(path):
    return str(Path(path).parent)


def join_path(a, b):
    return str(Path(a) / b)
