"""
Your first pytest test — warm up before writing tests in test_analysis.py.

pytest discovers any function whose name starts with test_.
No boilerplate class needed. Run: pytest first_test.py -v
"""


def add(a: int, b: int) -> int:
    # TODO: implement addition
    pass


def is_palindrome(s: str) -> bool:
    # TODO: return True if s reads the same forwards and backwards
    pass


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, -4) == -5


def test_add_zero():
    assert add(0, 42) == 42


def test_palindrome_true():
    assert is_palindrome("racecar") is True
    assert is_palindrome("level") is True


def test_palindrome_false():
    assert is_palindrome("hello") is False


def test_palindrome_single_char():
    assert is_palindrome("a") is True


if __name__ == "__main__":
    print(add(2, 3))
    print(is_palindrome("racecar"))
    print(is_palindrome("hello"))
    # Implement the functions above, then run: pytest first_test.py -v
