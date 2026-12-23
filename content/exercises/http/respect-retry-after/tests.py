def test_uses_retry_after():
    """Retry-After seconds win over the backoff"""
    assert wait_before_retry(Response(429, {"Retry-After": "7"}), 0) == 7


def test_any_case():
    """Header names match in any letter case"""
    assert wait_before_retry(Response(429, {"retry-after": "4"}), 0) == 4
    assert wait_before_retry(Response(429, {"RETRY-AFTER": "4"}), 0) == 4


def test_backoff_without_header():
    """With no header, the wait doubles per attempt"""
    waits = [wait_before_retry(Response(503, {}), n) for n in range(4)]
    assert waits == [0.5, 1.0, 2.0, 4.0]


def test_date_is_ignored():
    """An HTTP date is treated as missing"""
    response = Response(503, {"Retry-After": "Wed, 21 Oct 2015 07:28:00 GMT"})
    assert wait_before_retry(response, 1) == 1.0


def test_server_hint_capped():
    """A Retry-After longer than cap waits only cap"""
    assert wait_before_retry(Response(429, {"Retry-After": "3600"}), 0) == 30


def test_backoff_capped():
    """The backoff stops growing at cap"""
    assert wait_before_retry(Response(503, {}), 10) == 30


def test_zero():
    """Retry-After: 0 means retry now"""
    assert wait_before_retry(Response(429, {"Retry-After": "0"}), 2) == 0
