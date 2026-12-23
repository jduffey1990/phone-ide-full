def make(*words):
    t = Trie()
    for w in words:
        t.add(w)
    return t


def test_prefix():
    """Every word under the prefix, in alphabetical order"""
    assert make("car", "cart", "care", "cat", "dog").starting_with("car") == ["car", "care", "cart"]


def test_shorter_prefix():
    """A shorter prefix reaches more words"""
    assert make("car", "cart", "care", "cat", "dog").starting_with("ca") == ["car", "care", "cart", "cat"]


def test_word_inside_longer_word():
    """A stored word that is also a prefix of another is listed"""
    assert make("cart", "car").starting_with("car") == ["car", "cart"]


def test_prefix_only_not_a_word():
    """A prefix of a stored word is not itself a stored word"""
    assert make("cart").starting_with("car") == ["cart"]


def test_whole_word_as_prefix():
    """A whole word as the prefix finds itself"""
    assert make("cart").starting_with("cart") == ["cart"]


def test_no_match():
    """No word under the prefix gives an empty list"""
    assert make("car").starting_with("dog") == []


def test_prefix_longer_than_any_word():
    """A prefix longer than any word gives an empty list"""
    assert make("car").starting_with("cars") == []


def test_empty_prefix():
    """The empty prefix lists every word"""
    assert make("b", "a", "ab").starting_with("") == ["a", "ab", "b"]


def test_added_twice():
    """A word added twice is listed once"""
    assert make("cat", "car", "cat").starting_with("cat") == ["cat"]
