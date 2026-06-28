"""
Week 2 - Function Design Principles
===================================

Good functions follow a few design rules. This file demonstrates two of the
big ones the module focuses on:

    1. SCOPE        - where a variable "lives" and can be seen.
    2. ORDER OF     - Python defining a function does NOT run it; the body only
       EXECUTION      runs when the function is CALLED.

Other good habits shown here:
    - give functions clear, descriptive names
    - one function = one job
    - use parameters for input and `return` for output (instead of relying on
      global variables)
"""


# ---------------------------------------------------------------------------
# 1. SCOPE: local variables
# ---------------------------------------------------------------------------
# A variable created INSIDE a function is LOCAL - it only exists while the
# function runs and cannot be seen from outside.
def multiply_by_five(num):
    y = 5                 # `y` is a LOCAL variable - it lives only in here
    return num * y


# After multiply_by_five() finishes, `y` is gone. Trying to print(y) out here
# would raise a NameError, because `y` was local to the function.
#
#   >>> print(y)
#   NameError: name 'y' is not defined


# ---------------------------------------------------------------------------
# 2. ORDER OF EXECUTION
# ---------------------------------------------------------------------------
# Watch the order carefully below. Python reads the `def` line and remembers
# the function, but the indented body does NOT run until the function is
# actually called.
def sum_and_product(a, b):
    num_sum = a + b                                   # runs 1st (when called)
    num_prod = a * b                                  # runs 2nd (when called)
    print(f"{a} + {b} = {num_sum}")
    print(f"{a} * {b} = {num_prod}")


if __name__ == "__main__":
    # --- Scope demo ---
    result = multiply_by_five(10)
    print(f"10 * 5 = {result}")          # 50  (uses the local y inside)

    # --- Order of execution demo ---
    # These two assignments happen BEFORE the function is called.
    x = 3
    y = 5
    # Only NOW does the body of sum_and_product actually execute:
    sum_and_product(x, y)
    #   3 + 5 = 8
    #   3 * 5 = 15
