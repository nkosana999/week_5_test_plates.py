from plates import is_valid

def test_alphabetic():
    assert is_valid("77") == False

def test_zero():
    assert is_valid("KJ077") == False

def test_length():
    assert is_valid("J") == False
    assert is_valid("JBNH357") == False

def test_num_location():
    assert is_valid("JH98J") == False

def test_non_alnum():
    assert is_valid("JU!IO7") == False

