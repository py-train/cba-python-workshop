"""
Counter basics — warm up before using Counter in analysis.py.

Counter takes any iterable and counts element occurrences.
It behaves like a dict with .most_common() and arithmetic support.
"""
from collections import Counter


def count_words(text: str) -> Counter:
    # TODO: split text into words and return a Counter of word frequencies
    pass


def top_n(counter: Counter, n: int) -> list:
    # TODO: return the n most common (word, count) pairs
    pass


if __name__ == "__main__":
    sample = "the quick brown fox jumps over the lazy dog the fox"
    word_counts = count_words(sample)
    print("All counts:", dict(word_counts))
    print("Top 3:     ", top_n(word_counts, 3))
    # Expected:
    # All counts: {'the': 3, 'fox': 2, 'quick': 1, ...}
    # Top 3:      [('the', 3), ('fox', 2), ('quick', 1)]
