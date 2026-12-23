def test_ace_as_eleven():
    """An ace counted as 11 is the highest card"""
    assert blackjack_highest(["ace", "queen"]) == "blackjack ace"


def test_ace_as_one():
    """An ace that would bust at 11 counts as 1 and stops being highest"""
    assert blackjack_highest(["four", "ace", "ten"]) == "below ten"


def test_ace_below_six():
    """An ace counted as 1 loses even to a six"""
    assert blackjack_highest(["ace", "six", "five"]) == "below six"


def test_soft_seventeen():
    """An ace that still fits as 11 stays on top of a low card"""
    assert blackjack_highest(["ace", "six"]) == "below ace"


def test_ace_completes():
    """An ace counted as 1 can complete 21 without being the highest"""
    assert blackjack_highest(["ten", "jack", "ace"]) == "blackjack jack"


def test_two_aces_and_nine():
    """Of two aces only one counts as 11"""
    assert blackjack_highest(["ace", "ace", "nine"]) == "blackjack ace"


def test_two_aces():
    """Two aces alone are 12, not 22"""
    assert blackjack_highest(["ace", "ace"]) == "below ace"


def test_aces_cannot_rescue():
    """Two aces both counted as 1 cannot rescue a hand already at 20"""
    assert blackjack_highest(["king", "queen", "ace", "ace"]) == "above king"


def test_jack_over_ten():
    """A jack outranks a ten though both are worth 10"""
    assert blackjack_highest(["ten", "jack"]) == "below jack"


def test_order_free():
    """The highest card does not depend on the order of the hand"""
    assert blackjack_highest(["jack", "ten"]) == "below jack"


def test_queen_over_jack():
    """A queen outranks a jack"""
    assert blackjack_highest(["queen", "jack"]) == "below queen"


def test_king_first():
    """A king outranks a queen and a jack"""
    assert blackjack_highest(["king", "queen", "jack"]) == "above king"


def test_king_middle():
    """A king in the middle of the hand is still the highest"""
    assert blackjack_highest(["jack", "king", "queen"]) == "above king"


def test_face_over_numbers():
    """A face card outranks every number card"""
    assert blackjack_highest(["five", "six", "jack"]) == "blackjack jack"


def test_same_card_twice():
    """Two of the same card"""
    assert blackjack_highest(["ten", "ten"]) == "below ten"


def test_three_sevens():
    """Exactly 21 from three cards is a blackjack"""
    assert blackjack_highest(["seven", "seven", "seven"]) == "blackjack seven"


def test_five_cards():
    """Exactly 21 from five cards is a blackjack"""
    assert blackjack_highest(["two", "three", "four", "two", "ten"]) == "blackjack ten"


def test_above():
    """A total over 21 is above"""
    assert blackjack_highest(["nine", "eight", "five"]) == "above nine"


def test_above_with_tens():
    """Over 21 with cards worth 10"""
    assert blackjack_highest(["four", "ten", "king"]) == "above king"


def test_single_number():
    """A single number card"""
    assert blackjack_highest(["five"]) == "below five"


def test_single_ace():
    """A single ace counts as 11"""
    assert blackjack_highest(["ace"]) == "below ace"


def test_twelve_aces():
    """Twelve aces all count as 1 and an ace is still the highest card there is"""
    assert blackjack_highest(["ace"] * 12) == "below ace"


def test_twenty_one_aces():
    """Twenty-one aces make exactly 21"""
    assert blackjack_highest(["ace"] * 21) == "blackjack ace"
