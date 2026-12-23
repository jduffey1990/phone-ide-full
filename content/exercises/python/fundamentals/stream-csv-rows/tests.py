import io


def test_rows_become_dicts():
    """Each row is a dict keyed by the header"""
    rows = list(read_csv_streaming(io.StringIO("name,age\nada,36\nlin,41\n")))
    assert rows == [{"name": "ada", "age": "36"}, {"name": "lin", "age": "41"}]


def test_quoted_commas():
    """A comma inside quotes stays in one field"""
    rows = list(read_csv_streaming(io.StringIO('city,note\nParis,"a, b"\n')))
    assert rows == [{"city": "Paris", "note": "a, b"}]


def test_header_only_is_empty():
    """A file with only a header yields nothing"""
    assert list(read_csv_streaming(io.StringIO("a,b\n"))) == []


def test_reads_lazily():
    """Asking for one row reads only the lines it needs"""
    consumed = []

    def lines():
        for line in ["id,v\n", "1,a\n", "2,b\n", "3,c\n"]:
            consumed.append(line)
            yield line

    gen = read_csv_streaming(lines())
    assert next(gen) == {"id": "1", "v": "a"}
    assert len(consumed) <= 2
