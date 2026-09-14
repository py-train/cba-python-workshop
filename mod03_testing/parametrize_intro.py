"""
pytest parametrize — warm up before testing multiple incident scenarios.

@pytest.mark.parametrize runs one test function with many inputs,
avoiding copy-pasted near-identical test cases.
Run: pytest parametrize_intro.py -v
"""
import pytest


def celsius_to_fahrenheit(c: float) -> float:
    # TODO: implement F = C * 9/5 + 32
    pass


def classify_temp(celsius: float) -> str:
    # TODO: return "cold" if < 10, "mild" if 10-25 inclusive, "hot" if > 25
    pass


@pytest.mark.parametrize("celsius, expected_f", [
    (0,    32.0),
    (100,  212.0),
    (-40,  -40.0),
    (37,   98.6),
])
def test_celsius_to_fahrenheit(celsius, expected_f):
    # TODO: assert celsius_to_fahrenheit(celsius) == expected_f
    pass


@pytest.mark.parametrize("celsius, expected_label", [
    (-5,  "cold"),
    (10,  "mild"),
    (20,  "mild"),
    (30,  "hot"),
])
def test_classify_temp(celsius, expected_label):
    # TODO: assert classify_temp(celsius) == expected_label
    pass


if __name__ == "__main__":
    for c in [0, 100, 37, -40, -5, 20, 30]:
        f = celsius_to_fahrenheit(c)
        label = classify_temp(c)
        print(f"{c:>4}°C = {str(f):>6}°F  ({label})")
