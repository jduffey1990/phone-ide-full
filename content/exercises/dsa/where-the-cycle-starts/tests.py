def build(n, loop_to=None):
    """Nodes 0..n-1 in a line; if loop_to is set, the last node points back to node loop_to."""
    nodes = [ListNode(i) for i in range(n)]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes


def found_at(n, loop_to=None):
    """Position of the node cycle_start returns, None for None, -1 for a node from elsewhere."""
    nodes = build(n, loop_to)
    found = cycle_start(nodes[0])
    if found is None:
        return None
    return next((i for i, node in enumerate(nodes) if node is found), -1)


def test_cycle_in_the_middle():
    """Finds the node the tail points back to"""
    assert found_at(5, loop_to=1) == 1


def test_whole_list_is_a_cycle():
    """The head itself starts the cycle"""
    assert found_at(4, loop_to=0) == 0


def test_self_loop():
    """A last node pointing at itself"""
    assert found_at(3, loop_to=2) == 2


def test_long_tail_short_cycle():
    """A long lead-in to a short cycle"""
    assert found_at(12, loop_to=9) == 9


def test_no_cycle():
    """A list that ends has no cycle"""
    assert found_at(6) is None


def test_single_node_no_cycle():
    """A single node that ends has no cycle"""
    assert found_at(1) is None


def test_empty():
    """An empty list has no cycle"""
    assert cycle_start(None) is None


def test_long():
    """20,000 nodes with the cycle starting at 7,000"""
    assert found_at(20_000, loop_to=7_000) == 7_000


def test_constant_memory():
    """Memory use does not grow with the list (skipped where tracemalloc is unavailable)"""
    nodes = build(20_000, loop_to=7_000)
    try:
        import tracemalloc
    except ImportError:
        return
    tracemalloc.start()
    try:
        cycle_start(nodes[0])
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert peak < 64_000, f"used {peak} bytes of extra memory"
