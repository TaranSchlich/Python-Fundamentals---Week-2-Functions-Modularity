"""
Week 2 - User-Defined Functions: the basics
============================================

A function is a reusable, named block of code. You DEFINE it once with `def`,
then CALL it as many times as you like. This file walks through the four parts
of a function and the difference between parameters, arguments, and return
values.

Anatomy of a function:

    def  function_name ( parameters ) :      <- the "def" keyword, name, and a COLON
        <indented body>                       <- the work happens here
        return value                          <- hands a result back to the caller
"""


# ---------------------------------------------------------------------------
# 1. A simple function with one parameter and a return value
# ---------------------------------------------------------------------------
def celsius_to_fahrenheit(celsius):
    """Convert a Celsius temperature to Fahrenheit and return the result."""
    return (celsius * 9 / 5) + 32


# ---------------------------------------------------------------------------
# 2. Parameters vs. arguments
# ---------------------------------------------------------------------------
# A PARAMETER is the placeholder name in the definition (here: `number`).
# An ARGUMENT is the actual value you pass in when you CALL the function.
def square(number):
    """Return the square of a number."""
    return number * number


# ---------------------------------------------------------------------------
# 3. A function with more than one parameter
# ---------------------------------------------------------------------------
def mystery_function(first, second):
    """Return the larger of two values (i.e. it finds the maximum)."""
    if first > second:
        return first
    else:
        return second


# ---------------------------------------------------------------------------
# 4. return vs. print
# ---------------------------------------------------------------------------
# `print` only shows text on screen. `return` hands a value back so the rest
# of the program can keep using it. The function below RETURNS, so we can store
# its result in a variable and reuse it.
def add(a, b):
    """Return the sum of two values."""
    return a + b


if __name__ == "__main__":
    # Call celsius_to_fahrenheit and store the returned value
    result = celsius_to_fahrenheit(25)
    print(f"25C is {result}F")            # 25C is 77.0F

    # The same function, reused with different arguments (reusability!)
    print(f"100C is {celsius_to_fahrenheit(100)}F")   # 100C is 212.0F

    # square() takes one argument
    print(f"square(7) = {square(7)}")     # square(7) = 49

    # mystery_function() takes two arguments and returns the maximum
    print(f"max of 3 and 9 is {mystery_function(3, 9)}")   # 9

    # Because add() returns a value, we can feed it into more code
    total = add(10, 5)
    print(f"10 + 5 = {total}, and doubled = {total * 2}")  # 15, doubled = 30
