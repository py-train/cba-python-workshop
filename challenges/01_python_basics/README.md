# Challenge 01: Python Basics

Work through **eight small functions** that exercise core Python: strings,
lists, numbers, loops, conditionals, and slicing.

No imports are needed. No dictionaries are required. If you can write `for`
loops and `if` statements, you can solve every task here.

---

## Functions to implement

### 1. `shout(text)`

Return the text in uppercase with an exclamation mark appended.

```
shout("hello") → "HELLO!"
shout("")      → "!"
```

### 2. `first_last(text)`

Return a string containing just the first and last characters.

If the string has fewer than 2 characters, return the string as-is.

```
first_last("hello")  → "ho"
first_last("ab")     → "ab"
first_last("x")      → "x"
first_last("")        → ""
```

### 3. `is_palindrome(text)`

Return `True` if the text reads the same forwards and backwards,
ignoring case. Return `False` otherwise.

```
is_palindrome("Racecar") → True
is_palindrome("hello")   → False
is_palindrome("")         → True
```

### 4. `count_vowels(text)`

Return the number of vowels (a, e, i, o, u) in the text. Case-insensitive.

```
count_vowels("Hello World") → 3
count_vowels("rhythm")      → 0
```

### 5. `reverse_words(text)`

Reverse the order of words in a sentence. Words are separated by spaces.
Extra whitespace between words should collapse to a single space.

```
reverse_words("hello world")       → "world hello"
reverse_words("  Python  is  fun") → "fun is Python"
```

### 6. `middle_items(items)`

Given a list, return a new list that drops the first and last elements.

Return an empty list if the input has 2 or fewer elements.

```
middle_items([1, 2, 3, 4, 5]) → [2, 3, 4]
middle_items(["a", "b"])       → []
middle_items([42])             → []
```

### 7. `interleave(list_a, list_b)`

Combine two lists by alternating elements: first from `list_a`, then from
`list_b`, then `list_a`, and so on. If one list is longer, append its
remaining elements at the end.

```
interleave([1, 2, 3], ["a", "b", "c"]) → [1, "a", 2, "b", 3, "c"]
interleave([1, 2], ["a", "b", "c"])     → [1, "a", 2, "b", "c"]
interleave([], [1, 2])                  → [1, 2]
```

### 8. `compact(items)`

Return a new list with all "falsy" values removed.

In Python, `False`, `None`, `0`, `""`, and `[]` are all falsy.

```
compact([0, 1, "", "hello", None, True, False, [], 42]) → [1, "hello", True, 42]
compact([])                                              → []
```

---

## Running the tests

```bash
cd challenges/01_python_basics
pytest test_challenge.py -v
```

All 31 tests should pass when you are done.
