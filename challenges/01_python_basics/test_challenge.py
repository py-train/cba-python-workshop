"""Tests for Challenge 01 — Python Basics.

Do not modify this file. All 31 tests should pass when challenge.py is complete.
"""

import pytest
from challenge import (
    shout,
    first_last,
    is_palindrome,
    count_vowels,
    reverse_words,
    middle_items,
    interleave,
    compact,
)


# ── shout ─────────────────────────────────────────────────────────────────

class TestShout:
    def test_basic(self):
        assert shout("hello") == "HELLO!"

    def test_already_upper(self):
        assert shout("WOW") == "WOW!"

    def test_empty(self):
        assert shout("") == "!"


# ── first_last ────────────────────────────────────────────────────────────

class TestFirstLast:
    def test_normal(self):
        assert first_last("hello") == "ho"

    def test_two_chars(self):
        assert first_last("ab") == "ab"

    def test_single_char(self):
        assert first_last("x") == "x"

    def test_empty(self):
        assert first_last("") == ""


# ── is_palindrome ─────────────────────────────────────────────────────────

class TestIsPalindrome:
    def test_mixed_case(self):
        assert is_palindrome("Racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True


# ── count_vowels ──────────────────────────────────────────────────────────

class TestCountVowels:
    def test_mixed(self):
        assert count_vowels("Hello World") == 3

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_all_vowels(self):
        assert count_vowels("aEiOu") == 5

    def test_empty(self):
        assert count_vowels("") == 0


# ── reverse_words ─────────────────────────────────────────────────────────

class TestReverseWords:
    def test_two_words(self):
        assert reverse_words("hello world") == "world hello"

    def test_extra_spaces(self):
        assert reverse_words("  Python  is  fun") == "fun is Python"

    def test_single_word(self):
        assert reverse_words("hello") == "hello"

    def test_empty(self):
        assert reverse_words("") == ""


# ── middle_items ──────────────────────────────────────────────────────────

class TestMiddleItems:
    def test_normal(self):
        assert middle_items([1, 2, 3, 4, 5]) == [2, 3, 4]

    def test_three_items(self):
        assert middle_items(["a", "b", "c"]) == ["b"]

    def test_two_items(self):
        assert middle_items(["a", "b"]) == []

    def test_empty(self):
        assert middle_items([]) == []


# ── interleave ────────────────────────────────────────────────────────────

class TestInterleave:
    def test_equal_length(self):
        assert interleave([1, 2, 3], ["a", "b", "c"]) == [1, "a", 2, "b", 3, "c"]

    def test_first_shorter(self):
        assert interleave([1, 2], ["a", "b", "c"]) == [1, "a", 2, "b", "c"]

    def test_second_shorter(self):
        assert interleave([1, 2, 3], ["a"]) == [1, "a", 2, 3]

    def test_one_empty(self):
        assert interleave([], [1, 2]) == [1, 2]

    def test_both_empty(self):
        assert interleave([], []) == []


# ── compact ───────────────────────────────────────────────────────────────

class TestCompact:
    def test_mixed(self):
        assert compact([0, 1, "", "hello", None, True, False, [], 42]) == [1, "hello", True, 42]

    def test_empty(self):
        assert compact([]) == []

    def test_all_falsy(self):
        assert compact([0, "", None, False]) == []
