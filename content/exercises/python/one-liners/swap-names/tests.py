def test_swap_names():
    """Turn every 'Last, First' into 'First Last' by reusing the captured pieces: 'Lovelace, Ada'"""
    assert swap_names("Lovelace, Ada") == "Ada Lovelace"
    assert swap_names("Lovelace, Ada and Hopper, Grace") == "Ada Lovelace and Grace Hopper"
    assert swap_names("no comma here") == "no comma here"
