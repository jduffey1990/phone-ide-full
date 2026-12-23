def test_two_operands_then_operator():
    """Two operands, then their operator"""
    assert eval_rpn(["2", "1", "+"]) == 3


def test_result_feeds_next_operator():
    """A result becomes an operand of the next operator"""
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9


def test_subtraction_order():
    """Subtraction: the earlier value is the left side"""
    assert eval_rpn(["5", "3", "-"]) == 2


def test_division_order():
    """Division: the earlier value is the left side"""
    assert eval_rpn(["8", "2", "/"]) == 4


def test_division_drops_fraction():
    """Division drops the fraction: 13 / 5 is 2"""
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6


def test_division_rounds_toward_zero():
    """A negative quotient rounds toward zero: 7 / -2 is -3"""
    assert eval_rpn(["7", "-2", "/"]) == -3


def test_negative_number_is_an_operand():
    """A token like -4 is a number, not a minus sign"""
    assert eval_rpn(["3", "-4", "+"]) == -1


def test_single_number():
    """A single number is its own value"""
    assert eval_rpn(["42"]) == 42


def test_long_expression():
    """A long expression using every operator"""
    tokens = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
    assert eval_rpn(tokens) == 22
