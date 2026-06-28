"""
Week 2 - Modularity, Reusability, and Abstraction
==================================================

These three ideas are WHY functions matter. This file demonstrates each one
with a tiny example.

    Modularity   - break code into smaller, purpose-built pieces.
    Reusability  - define a function once, use it over and over without
                   rewriting the same code.
    Abstraction  - when you USE a function you only need to know WHAT it does,
                   not HOW it works inside.

Bonus: breaking code into functions LOWERS the risk of typos and errors,
because each piece is small, named, and tested once instead of copy-pasted.
"""


# ---------------------------------------------------------------------------
# MODULARITY - one small, single-purpose function per job
# ---------------------------------------------------------------------------
# Instead of one giant block of code, the work is split into purpose-built
# pieces. Each function does exactly one thing.
def calculate_subtotal(price, quantity):
    """Return the cost of `quantity` items at `price` each."""
    return price * quantity


def apply_tax(amount, tax_rate):
    """Return `amount` with a tax rate (e.g. 0.07 for 7%) added on."""
    return amount + (amount * tax_rate)


def format_dollars(amount):
    """Return a number formatted as a dollar string, e.g. 12.5 -> '$12.50'."""
    return f"${amount:.2f}"


# ---------------------------------------------------------------------------
# REUSABILITY - call the same functions repeatedly with different inputs
# ---------------------------------------------------------------------------
def receipt_line(item_name, price, quantity, tax_rate):
    """Build one receipt line by REUSING the small functions above."""
    subtotal = calculate_subtotal(price, quantity)
    total = apply_tax(subtotal, tax_rate)
    return f"{item_name}: {format_dollars(total)}"


if __name__ == "__main__":
    # ABSTRACTION in action: we call these functions and trust WHAT they do.
    # We don't have to re-read how the math works every time we use them.
    print(receipt_line("Bagels",  1.25, 6, 0.07))
    print(receipt_line("Muffins", 2.50, 4, 0.07))
    print(receipt_line("Coffee",  3.00, 2, 0.07))

    # Reusability: the SAME calculate_subtotal function, used again on its own.
    print(f"12 cookies subtotal: {format_dollars(calculate_subtotal(0.75, 12))}")
