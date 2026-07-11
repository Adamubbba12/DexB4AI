"""
utils/number_formatter.py
DexB4AI Number Formatter
"""


def format_number(value):

    try:
        value = float(value)
    except (TypeError, ValueError):
        return "0"

    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.2f}B"

    if value >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"

    if value >= 1_000:
        return f"{value / 1_000:.2f}K"

    return f"{value:.2f}".rstrip("0").rstrip(".")


if __name__ == "__main__":

    tests = [
        65.99,
        1498,
        2898.62,
        125000,
        1500000,
        3250000000,
    ]

    for value in tests:
        print(value, "->", format_number(value))
