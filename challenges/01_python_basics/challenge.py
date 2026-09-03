"""Challenge 01 — Python Basics.

Implement the eight functions below using only built-in Python (no imports).
Do not change the function names or what they accept/return.
Run `pytest test_challenge.py -v` to check your work.

HOW TO USE THIS FILE
--------------------
1. Read each function's description — it tells you what to do and shows an
   example with the expected output.
2. Replace `pass` with your code.
3. You can test manually by running:  python challenge.py
   The sample data and a quick check are at the bottom of this file.
4. When ready, run the full test suite:  pytest test_challenge.py -v

NOTE ON SYNTAX
--------------
You will see hints like  -> str  or  -> list  after some function names.
These are "type hints" — they simply document what type the function returns.
You can ignore them; they do not affect how the code runs. For example:

    def shout(text) -> str:     # -> str just means "this function returns a string"
"""


# ── Functions to implement ────────────────────────────────────────────────

def shout(text):
    """Return the text in UPPERCASE with '!' appended.

    Example:
        shout("hello") → "HELLO!"
        shout("")      → "!"
    """
    pass


def first_last(text):
    """Return a string with just the first and last characters.
    If the text has fewer than 2 characters, return it as-is.

    Example:
        first_last("hello") → "ho"
        first_last("ab")    → "ab"
        first_last("x")     → "x"
        first_last("")      → ""
    """
    pass


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards (ignore case).

    Example:
        is_palindrome("Racecar") → True
        is_palindrome("hello")   → False
        is_palindrome("")        → True
    """
    pass


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in the text. Case-insensitive.

    Example:
        count_vowels("Hello World") → 3
        count_vowels("rhythm")      → 0
    """
    pass


def reverse_words(text):
    """Reverse the order of words. Extra whitespace collapses to single spaces.

    Example:
        reverse_words("hello world")       → "world hello"
        reverse_words("  Python  is  fun") → "fun is Python"
    """
    pass


def middle_items(items):
    """Return a new list with the first and last elements removed.
    If the list has 2 or fewer elements, return an empty list.

    'items' is a list — for example [1, 2, 3, 4, 5] or ["a", "b"].

    Example:
        middle_items([1, 2, 3, 4, 5]) → [2, 3, 4]
        middle_items(["a", "b"])       → []
        middle_items([42])             → []
    """
    pass


def interleave(list_a, list_b):
    """Alternate elements from two lists. If one is longer, append the rest.

    'list_a' and 'list_b' are both lists.

    Example:
        interleave([1, 2, 3], ["a", "b", "c"]) → [1, "a", 2, "b", 3, "c"]
        interleave([1, 2], ["a", "b", "c"])     → [1, "a", 2, "b", "c"]
        interleave([], [1, 2])                  → [1, 2]
    """
    pass


def compact(items):
    """Return a new list with all 'falsy' values removed.
    In Python: False, None, 0, "", and [] are all falsy.

    Example:
        compact([0, 1, "", "hello", None, True, False, [], 42])
        → [1, "hello", True, 42]
    """
    pass


# ── Quick manual check (run: python challenge.py) ────────────────────────

if __name__ == "__main__":
    print('shout("hello")      →', shout("hello"))
    print('first_last("hello") →', first_last("hello"))
    print('is_palindrome("Racecar") →', is_palindrome("Racecar"))
    print('count_vowels("Hello World") →', count_vowels("Hello World"))
    print('reverse_words("hello world") →', reverse_words("hello world"))
    print('middle_items([1,2,3,4,5]) →', middle_items([1, 2, 3, 4, 5]))
    print('interleave([1,2,3], ["a","b","c"]) →', interleave([1, 2, 3], ["a", "b", "c"]))
    print('compact([0,1,"",None,True,42]) →', compact([0, 1, "", None, True, 42]))
