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
| [`NOTES.md`](NOTES.md) | Study notes | concept summary for the whole module |

> **In progress:** the **Dog Years** discussion challenge and the **bake-shop
> inventory** activity are part of this module and will be added here as I
> complete them.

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
```

## Learning objectives

By the end of this module I can:
- Understand the importance of modularity, reusability, and abstraction in programming
- Design, create, and execute user-defined functions
- Understand and apply function design best practices
- Understand Python modules, including the role of `import` and `pip` commands
