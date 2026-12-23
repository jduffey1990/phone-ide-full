def any_order(groups):
    if not isinstance(groups, (list, tuple)):
        return groups
    return sorted(sorted(g) for g in groups)


def test_three_groups():
    """Six words fall into three groups"""
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert any_order(result) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_empty_list():
    """No words means no groups"""
    assert any_order(group_anagrams([])) == []


def test_empty_string():
    """The empty string is its own group"""
    assert any_order(group_anagrams([""])) == [[""]]


def test_single_word():
    """A single word is a group of one"""
    assert any_order(group_anagrams(["a"])) == [["a"]]


def test_no_anagrams():
    """Words with no anagram partner are separate groups"""
    assert any_order(group_anagrams(["abc", "def"])) == [["abc"], ["def"]]


def test_repeated_word():
    """A repeated word appears in its group each time"""
    assert any_order(group_anagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]


def test_same_letters_different_counts():
    """Same letters with different counts are different groups: aab and abb"""
    result = group_anagrams(["aab", "aba", "abb"])
    assert any_order(result) == [["aab", "aba"], ["abb"]]


def test_different_lengths():
    """A word is not grouped with a longer word that contains its letters"""
    result = group_anagrams(["ab", "ba", "abc", "cab", "bca", "x"])
    assert any_order(result) == [["ab", "ba"], ["abc", "bca", "cab"], ["x"]]


def test_two_empty_strings():
    """Two empty strings share a group"""
    assert any_order(group_anagrams(["", "", "b"])) == [["", ""], ["b"]]
