def test_sentence():
    """A sentence with spaces, punctuation and capitals is a palindrome"""
    assert is_palindrome("A man, a plan, a canal: Panama") == True


def test_not_a_palindrome():
    """A sentence that does not mirror is not a palindrome"""
    assert is_palindrome("race a car") == False


def test_plain_word_mismatch():
    """A plain word that does not mirror is not a palindrome"""
    assert is_palindrome("abc") == False


def test_empty():
    """An empty string is a palindrome"""
    assert is_palindrome("") == True


def test_only_space():
    """A string that is only a space is a palindrome"""
    assert is_palindrome(" ") == True


def test_only_punctuation():
    """A string of only punctuation is a palindrome"""
    assert is_palindrome(".,") == True


def test_single_letter():
    """A single letter is a palindrome"""
    assert is_palindrome("a") == True


def test_case_ignored():
    """Case is ignored: Madam"""
    assert is_palindrome("Madam") == True


def test_digit_and_letter_differ():
    """A digit and a letter do not match: 0P"""
    assert is_palindrome("0P") == False


def test_digits_count():
    """Digits count and a space between them does not: 123 21"""
    assert is_palindrome("123 21") == True


def test_underscore_ignored():
    """The underscore is neither a letter nor a digit: ab_a"""
    assert is_palindrome("ab_a") == True


def test_quotes_ignored():
    """Quotes are skipped: No 'x' in Nixon"""
    assert is_palindrome("No 'x' in Nixon") == True


def test_long_near_miss():
    """200,000 characters with one off-center mismatch finish in time"""
    assert is_palindrome("a" * 100000 + "b" + "a" * 99999) == False
