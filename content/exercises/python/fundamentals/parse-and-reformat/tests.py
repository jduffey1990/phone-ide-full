def test_padded():
    assert reformat("03/15/2022") == "2022-03-15"


def test_unpadded_input_gets_padded_output():
    assert reformat("3/5/2022") == "2022-03-05"


def test_december():
    assert reformat("12/31/1999") == "1999-12-31"
