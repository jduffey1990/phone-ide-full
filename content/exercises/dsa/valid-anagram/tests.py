def test_rearranged():
    """The same letters in another order are an anagram"""
    assert is_anagram("anagram", "nagaram") == True


def test_different_letter():
    """One different letter is not an anagram"""
    assert is_anagram("rat", "car") == False


def test_same_letters_different_counts():
    """Same letters with different counts are not an anagram: aacc and ccac"""
    assert is_anagram("aacc", "ccac") == False


def test_second_is_longer():
    """An extra letter in the second string is not an anagram"""
    assert is_anagram("a", "ab") == False


def test_second_is_shorter():
    """A missing letter in the second string is not an anagram"""
    assert is_anagram("ab", "a") == False


def test_both_empty():
    """Two empty strings are anagrams"""
    assert is_anagram("", "") == True


def test_identical():
    """A word is an anagram of itself"""
    assert is_anagram("listen", "listen") == True


def test_case_sensitive():
    """Uppercase and lowercase are different characters"""
    assert is_anagram("Ab", "ab") == False
