def test_missing_connections_in_order():
    """Missing connections are listed by first node, then second"""
    assert transitivity_relations(["(1,1,1)", "(1,0,0)", "(0,1,0)"]) == "(1,2)-(2,0)"


def test_already_transitive():
    """A matrix that already has every shortcut is transitive"""
    assert transitivity_relations(["(1,1,1)", "(0,1,1)", "(0,0,1)"]) == "transitive"


def test_three_hop_chain():
    """A three-hop chain needs its end-to-end connection, not only the two-hop ones"""
    rows = ["(0,1,0,0)", "(0,0,1,0)", "(0,0,0,1)", "(0,0,0,0)"]
    assert transitivity_relations(rows) == "(0,2)-(0,3)-(1,3)"


def test_self_connections_in_a_chain():
    """Self connections in the input change nothing"""
    rows = ["(0,1,0,0)", "(0,0,1,0)", "(0,0,1,1)", "(0,0,0,1)"]
    assert transitivity_relations(rows) == "(0,2)-(0,3)-(1,3)"


def test_middle_nodes_out_of_order():
    """A chain 0 to 2 to 1 to 3 is closed even though its middle nodes are out of order"""
    rows = ["(0,0,1,0)", "(0,0,0,1)", "(0,1,0,0)", "(0,0,0,0)"]
    assert transitivity_relations(rows) == "(0,1)-(0,3)-(2,3)"


def test_chain_pointing_backwards():
    """A chain from high numbers to low is closed in its own direction"""
    rows = ["(0,0,0,0)", "(1,0,0,0)", "(0,1,0,0)", "(0,0,1,0)"]
    assert transitivity_relations(rows) == "(2,0)-(3,0)-(3,1)"


def test_five_node_chain():
    """A five-node chain needs all six shortcuts"""
    rows = ["(0,1,0,0,0)", "(0,0,1,0,0)", "(0,0,0,1,0)", "(0,0,0,0,1)", "(0,0,0,0,0)"]
    assert transitivity_relations(rows) == "(0,2)-(0,3)-(0,4)-(1,3)-(1,4)-(2,4)"


def test_unrelated_connections():
    """Two connections that share no node are transitive"""
    rows = ["(0,1,0,0)", "(0,0,0,0)", "(0,0,1,1)", "(0,0,0,1)"]
    assert transitivity_relations(rows) == "transitive"


def test_only_the_chain_with_a_gap():
    """Only the chain with a gap is reported, not the separate connection"""
    rows = ["(0,1,0,0,0)", "(0,0,1,0,0)", "(0,0,0,0,0)", "(0,0,0,0,1)", "(0,0,0,0,0)"]
    assert transitivity_relations(rows) == "(0,2)"


def test_three_node_cycle():
    """A cycle needs every reverse connection, and no node to itself"""
    assert transitivity_relations(["(0,1,0)", "(0,0,1)", "(1,0,0)"]) == "(0,2)-(1,0)-(2,1)"


def test_five_node_cycle():
    """A five-node cycle needs every pair it does not already have"""
    rows = ["(0,1,0,0,0)", "(0,0,1,0,0)", "(0,0,0,1,0)", "(0,0,0,0,1)", "(1,0,0,0,0)"]
    expected = "(0,2)-(0,3)-(0,4)-(1,0)-(1,3)-(1,4)-(2,0)-(2,1)-(2,4)-(3,0)-(3,1)-(3,2)-(4,1)-(4,2)-(4,3)"
    assert transitivity_relations(rows) == expected


def test_two_way_pair():
    """A two-way pair is transitive, because a node to itself is ignored"""
    assert transitivity_relations(["(0,1)", "(1,0)"]) == "transitive"


def test_single_connection():
    """A single connection is transitive"""
    assert transitivity_relations(["(0,1)", "(0,0)"]) == "transitive"


def test_no_connections():
    """No connections at all is transitive"""
    assert transitivity_relations(["(0,0,0)", "(0,0,0)", "(0,0,0)"]) == "transitive"


def test_fully_connected():
    """A fully connected matrix is transitive"""
    assert transitivity_relations(["(1,1,1,1,1)"] * 5) == "transitive"
