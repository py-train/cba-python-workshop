"""
Dataclass basics — warm up before defining the Incident dataclass.

@dataclass auto-generates __init__, __repr__, and __eq__ from field annotations.
No boilerplate needed: just declare fields with type hints.
"""
from dataclasses import dataclass


# TODO: Add the @dataclass decorator and field annotations to Book.
# Fields: title (str), author (str), pages (int), available (bool)
class Book:
    pass


def summarize(book: Book) -> str:
    # TODO: return a string like "Title by Author (N pages)"
    pass


if __name__ == "__main__":
    b = Book(title="Clean Code", author="Robert Martin", pages=431, available=True)
    print(b)
    # Expected: Book(title='Clean Code', author='Robert Martin', pages=431, available=True)

    print(summarize(b))
    # Expected: Clean Code by Robert Martin (431 pages)

    b2 = Book(title="Clean Code", author="Robert Martin", pages=431, available=True)
    print("Equal?", b == b2)
    # Expected: Equal? True   <-- @dataclass generates __eq__ for free
