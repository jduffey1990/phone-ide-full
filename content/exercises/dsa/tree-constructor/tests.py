def test_valid_tree():
    """Five edges that form one binary tree"""
    assert tree_constructor(["(1,2)", "(2,4)", "(5,7)", "(7,2)", "(9,5)"]) == True


def test_three_children():
    """A parent with three children is not binary"""
    assert tree_constructor(["(1,2)", "(3,2)", "(2,12)", "(5,2)"]) == False


def test_two_parents():
    """A child listed under two parents is not a tree"""
    assert tree_constructor(["(1,2)", "(1,3)"]) == False


def test_two_roots():
    """Two separate trees are not one tree"""
    assert tree_constructor(["(1,2)", "(3,4)"]) == False


def test_single_edge():
    """A single edge is a tree"""
    assert tree_constructor(["(1,2)"]) == True


def test_two_children_allowed():
    """Two children under one parent is allowed"""
    assert tree_constructor(["(1,2)", "(3,2)"]) == True


def test_two_parents_one_root():
    """Two parents fail even when there is a single root"""
    assert tree_constructor(["(1,2)", "(1,3)", "(2,3)"]) == False


def test_multi_digit_labels():
    """Labels can have more than one digit"""
    assert tree_constructor(["(12,3)", "(1,12)", "(2,12)"]) == True


def test_same_edge_twice():
    """The same edge listed twice gives that child two parents"""
    assert tree_constructor(["(1,2)", "(1,2)"]) == False
