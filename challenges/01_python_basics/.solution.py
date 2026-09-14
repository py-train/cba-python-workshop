"""Reference solution — not distributed to participants."""


def shout(text):
    return text.upper() + "!"


def first_last(text):
    if len(text) < 2:
        return text
    return text[0] + text[-1]


def is_palindrome(text):
    lower = text.lower()
    return lower == lower[::-1]


def count_vowels(text):
    count = 0
    for char in text.lower():
        if char in "aeiou":
            count += 1
    return count


def reverse_words(text):
    words = text.split()
    words.reverse()
    return " ".join(words)


def middle_items(items):
    if len(items) <= 2:
        return []
    return items[1:-1]


def interleave(list_a, list_b):
    result = []
    i = 0
    while i < len(list_a) or i < len(list_b):
        if i < len(list_a):
            result.append(list_a[i])
        if i < len(list_b):
            result.append(list_b[i])
        i += 1
    return result


def compact(items):
    result = []
    for item in items:
        if item:
            result.append(item)
    return result
