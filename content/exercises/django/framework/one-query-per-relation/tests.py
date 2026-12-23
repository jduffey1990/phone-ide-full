AUTHORS = {1: "Le Guin", 2: "Herbert", 3: "Butler"}


def make_loader():
    calls = []

    def load_authors(ids):
        calls.append(list(ids))
        if None in ids:
            raise ValueError("None is not an id: WHERE id IN (NULL) matches nothing")
        return {i: AUTHORS[i] for i in ids if i in AUTHORS}

    return load_authors, calls


BOOKS = [
    {"title": "Dune", "author_id": 2},
    {"title": "Kindred", "author_id": 3},
    {"title": "Dune Messiah", "author_id": 2},
    {"title": "Anonymous Tales", "author_id": None},
]


def test_one_call():
    """Four books, one call to load_authors"""
    load, calls = make_loader()
    books_with_authors(BOOKS, load)
    assert len(calls) == 1


def test_each_id_once():
    """Each author id is asked for once, and never None"""
    load, calls = make_loader()
    books_with_authors(BOOKS, load)
    assert sorted(calls[0]) == [2, 3]


def test_result():
    """Names land on the right books, in book order"""
    load, calls = make_loader()
    assert [b["author"] for b in books_with_authors(BOOKS, load)] == ["Herbert", "Butler", "Herbert", None]


def test_nothing_to_load():
    """No books, no call"""
    load, calls = make_loader()
    books_with_authors([], load)
    assert calls == []
