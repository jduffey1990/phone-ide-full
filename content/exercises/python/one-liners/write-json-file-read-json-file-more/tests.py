import os
import tempfile


class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def file_roundtrip(m):
    def run(p):
        m.write_file(p, "a\nb\n")
        m.append_to_file(p, "c\n")
        return m.read_file(p) == "a\nb\nc\n" and m.read_file_lines(p) == ["a", "b", "c"]
    return with_tmpfile(run)

def json_file_roundtrip(m):
    def run(p):
        m.write_json_file(p, {"a": [1, None]})
        return m.read_json_file(p) == {"a": [1, None]}
    return with_tmpfile(run)

def pathlib_roundtrip(m):
    def run(p):
        m.write_file_pathlib(p, "hi")
        return m.read_file_pathlib(p) == "hi" and m.file_exists(p) is True and m.file_exists(p + ".nope") is False
    return with_tmpfile(run)

def with_tmpfile(run):
    fd, path = tempfile.mkstemp(suffix=".txt")
    os.close(fd)
    try:
        return run(path)
    finally:
        for p in (path, path + ".nope"):
            if os.path.exists(p):
                os.remove(p)


def test_write_json_file___read_json_file():
    """write_json_file / read_json_file"""
    assert json_file_roundtrip(m)


def test_write_file___read_file___read_file_lines___append_to_file():
    """write_file / read_file / read_file_lines / append_to_file"""
    assert file_roundtrip(m)


def test_write_file_pathlib___read_file_pathlib___file_exists():
    """write_file_pathlib / read_file_pathlib / file_exists"""
    assert pathlib_roundtrip(m)
