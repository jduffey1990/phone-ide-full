def test_fib():
    """The nth Fibonacci number (0, 1, 1, 2, 3, 5...), from a plain recursive helper defined insi"""
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(10) == 55
    assert fib(30) == 832040
