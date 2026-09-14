"""
pytest fixtures — warm up before using the sample_incidents fixture in test_analysis.py.

Fixtures set up shared test state. pytest injects them by name into test parameters.
Run: pytest fixtures_intro.py -v
"""
import pytest


class ShoppingCart:
    def __init__(self):
        self.items: list[dict] = []

    def add(self, name: str, price: float):
        self.items.append({"name": name, "price": price})

    def total(self) -> float:
        return sum(item["price"] for item in self.items)

    def count(self) -> int:
        return len(self.items)


@pytest.fixture
def empty_cart():
    # TODO: return a new ShoppingCart instance
    pass


@pytest.fixture
def cart_with_items():
    # TODO: return a ShoppingCart with 3 items already added
    # Hint: create a cart, call .add() three times, then return it
    pass


def test_empty_cart_total(empty_cart):
    assert empty_cart.total() == 0.0


def test_empty_cart_count(empty_cart):
    assert empty_cart.count() == 0


def test_add_item(empty_cart):
    empty_cart.add("apple", 1.50)
    assert empty_cart.count() == 1
    assert empty_cart.total() == 1.50


def test_preloaded_cart_count(cart_with_items):
    assert cart_with_items.count() == 3


def test_preloaded_cart_total(cart_with_items):
    assert cart_with_items.total() > 0


if __name__ == "__main__":
    cart = ShoppingCart()
    cart.add("apple", 1.50)
    cart.add("bread", 2.75)
    print(f"Total: {cart.total()}, Count: {cart.count()}")
