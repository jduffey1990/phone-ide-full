class Versions:
    """Versions 1..n, bad from first_bad on. Counts checks and refuses versions out of range."""

    def __init__(self, n, first_bad):
        self.n = n
        self.first_bad = first_bad
        self.checks = 0

    def is_bad(self, version):
        if not 1 <= version <= self.n:
            raise ValueError(f"version {version} does not exist: versions run from 1 to {self.n}")
        self.checks += 1
        return version >= self.first_bad


def find(n, first_bad):
    return first_bad_version(n, Versions(n, first_bad).is_bad)


def test_bug_in_the_middle():
    """The bug went in partway through"""
    assert find(5, 4) == 4


def test_only_version():
    """The only version is the bad one"""
    assert find(1, 1) == 1


def test_bad_from_the_start():
    """Every version is bad: the answer is 1"""
    assert find(10, 1) == 1


def test_only_the_last_is_bad():
    """Only the last version is bad"""
    assert find(10, 10) == 10


def test_first_bad_is_a_midpoint():
    """A bad midpoint can itself be the answer"""
    assert find(3, 2) == 2


def test_two_versions_second_bad():
    """Two versions, the second one bad"""
    assert find(2, 2) == 2


def test_few_checks():
    """A million versions take no more than 25 checks"""
    versions = Versions(1_000_000, 123_456)
    found = first_bad_version(1_000_000, versions.is_bad)
    assert [found, versions.checks <= 25] == [123_456, True]

