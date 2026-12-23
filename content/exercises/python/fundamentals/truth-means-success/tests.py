def test_clean_success_is_truthy():
    """Success with no warnings is truthy"""
    assert bool(Result(True, [])) == True


def test_failure_with_warnings_is_falsy():
    """Failure is falsy even with warnings"""
    assert bool(Result(False, ["row 3 skipped"])) == False


def test_if_statement():
    """An if statement sees the same thing"""
    outcome = "imported" if Result(True, []) else "failed"
    assert outcome == "imported"


def test_len_kept():
    """len() still counts warnings"""
    assert len(Result(True, ["a", "b"])) == 2
