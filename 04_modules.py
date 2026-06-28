"""
Week 2 - Modules
================

A MODULE is a reusable program made up of definitions, statements, and
functions. You bring a module's tools into your program with `import`.

Two places modules come from:
    - Python Standard Library : built-in modules that ship WITH Python
                                (math, random, datetime, ...). No install needed.
    - Python Package Index (PyPI) : external packages built by the community,
                                installed with the `pip` tool
                                (e.g. `pip install pandas`).

You can also write your OWN modules - any .py file of functions can be
imported into another file.
"""

# Import whole modules from the Standard Library (no pip install required).
import math
import random
from datetime import date     # import just one name FROM a module


# ---------------------------------------------------------------------------
# Using the math module
# ---------------------------------------------------------------------------
def circle_area(radius):
    """Return the area of a circle using math.pi from the standard library."""
    return math.pi * radius ** 2


# ---------------------------------------------------------------------------
# Using the random module
# ---------------------------------------------------------------------------
def roll_die():
    """Return a random integer from 1 to 6, like rolling a die."""
    return random.randint(1, 6)


if __name__ == "__main__":
    # math
    print(f"Area of a circle with radius 3: {circle_area(3):.2f}")
    print(f"Square root of 144 is {math.sqrt(144)}")

    # random
    print(f"You rolled a {roll_die()}")

    # datetime
    print(f"Today's date is {date.today()}")

    # ---- Installing external packages (PyPI) ----
    # Standard-library modules above need no install. To use an EXTERNAL
    # package you would first run this in a terminal (not inside Python):
    #
    #     pip install pandas
    #
    # ...and then `import pandas` in your code. We don't import pandas here so
    # this file stays runnable with only the standard library.
