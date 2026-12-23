from pathlib import Path


def file_extension(path):
    return Path(path).suffix


def file_stem(path):
    return Path(path).stem


def file_name(path):
    return Path(path).name
