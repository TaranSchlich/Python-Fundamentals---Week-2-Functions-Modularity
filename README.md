# Python Fundamentals — Week 2: Functions and Modularity

Week 2 coursework from a Python Fundamentals course, covering **functions and
modularity**: what functions are, why they matter, how to design them well, and
how to use Python modules — building toward a graded business-case activity on
inventory management for a specialty bake shop.

Each file is a small, self-contained, runnable program that demonstrates one
concept, documented with comments and clear variable names.

## Repository contents

| File | Topic | What it demonstrates |
|------|-------|----------------------|
| [`01_functions_basics.py`](01_functions_basics.py) | User-defined functions | `def`, parameters vs. arguments, `return` vs. `print` |
| [`02_modularity_reusability_abstraction.py`](02_modularity_reusability_abstraction.py) | Core principles | breaking work into small reusable pieces you can trust |
| [`03_function_design_principles.py`](03_function_design_principles.py) | Design principles | variable scope (local), order of execution |
| [`04_modules.py`](04_modules.py) | Modules | `import`, the standard library (`math`, `random`, `datetime`), and `pip` |
| [`05_assignment2_cookie_store.py`](05_assignment2_cookie_store.py) | **Graded assignment** | Ben's Cookies bake-shop ordering system (nested dictionaries + reusable functions + `while`/`if` logic) |
| [`06_discussion_challenge_dog_years.py`](06_discussion_challenge_dog_years.py) | Discussion challenge | calculates a dog's "human age" from its age and weight |
| [`NOTES.md`](NOTES.md) | Study notes | concept summary for the whole module |

## Featured assignment — Ben's Cookies Ordering System

The capstone assignment ([`05_assignment2_cookie_store.py`](05_assignment2_cookie_store.py))
acts as the bake shop's data analyst: it stores each day's five-cookie menu in a
**nested dictionary** (price + stock per cookie) and builds a kiosk
`customer_order` function with **incremental development**.

When a customer orders, the function:
- confirms the cookie is on today's menu (`while item not in menu`),
- checks there's enough stock to fill the order,
- lets the customer change the amount or cookie (or leave) if there isn't,
- subtracts the order from inventory, totals the charge, and thanks them.

Because the menu is passed in as a `menu` **parameter**, the same functions work
for any day — `print_menu(monday_menu)`, `customer_order(tuesday_menu)`, etc.

Originally built in Google Colab
([notebook link](https://colab.research.google.com/drive/1nsEqTi4I-dA-xHolTN4VxYxOiKobo9-7?usp=sharing)).

## Concepts covered

- **Modularity, reusability, abstraction** — why functions matter
- **User-defined functions** — `def`, parameters, arguments, return values
- **Function design** — scope (local vs. global), order of execution, one job per function
- **Modules** — `import`, the Python Standard Library, PyPI, and `pip install`

## Running the code

All files use only the Python standard library — no installs required.

```bash
python 01_functions_basics.py
python 02_modularity_reusability_abstraction.py
python 03_function_design_principles.py
python 04_modules.py
python 05_assignment2_cookie_store.py
python 06_discussion_challenge_dog_years.py
```

> **Note:** `05_assignment2_cookie_store.py` prints the daily menu when run; its
> `customer_order` function is interactive (it uses `input()`), so call it from a
> Python session or uncomment a line in the file's `__main__` block to try it.

## Learning objectives

By the end of this module I can:
- Understand the importance of modularity, reusability, and abstraction in programming
- Design, create, and execute user-defined functions
- Understand and apply function design best practices
- Understand Python modules, including the role of `import` and `pip` commands
