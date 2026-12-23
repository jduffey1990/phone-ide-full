class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def job_ok(m):
    J = m.Job
    jobs = sorted([J(2, "b"), J(1, "z"), J(1, "a")])
    return [(j.priority, j.name) for j in jobs] == [(1, "a"), (1, "z"), (2, "b")]


def test_Job():
    """Job"""
    assert job_ok(m)
