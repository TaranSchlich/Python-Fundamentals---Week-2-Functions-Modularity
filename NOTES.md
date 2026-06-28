# Week 2 Study Notes — Functions and Modularity

My notes from Module 3 of Python Fundamentals. Last week was about **control
flow** (making decisions and repeating work). This week is about **functions** —
named, reusable blocks of code — and the ideas that make them so powerful.

---

## 1. Modularity, Reusability, and Abstraction

These three words explain *why* functions matter.

| Idea | What it means |
|------|---------------|
| **Modularity** | Break code into smaller, purpose-built pieces. |
| **Reusability** | Define a function once, use it over and over without rewriting the same code. |
| **Abstraction** | When you *use* a function you only need to know **what** it does, not **how** it works inside. |

- **User-defined functions** are functions *we* write — they are **not**
  automatically built into Python.
- Breaking code into functions **lowers** the risk of typos and errors (each
  small piece is written and tested once instead of copy-pasted everywhere).

---

## 2. User-Defined Functions

A function has four parts:

```python
def celsius_to_fahrenheit(celsius):     # def keyword + name + parameters + COLON
    return (celsius * 9/5) + 32          # indented body, with a return value

result = celsius_to_fahrenheit(25)       # CALL the function, store the result
```

- Start every definition with the **`def`** keyword.
- The header line **ends with a colon** `:` and the body is **indented**.
- The function's **name** is the word right after `def`
  (e.g. in `def square(number):`, the name is `square`).
- **Parameter** = the placeholder name in the definition.
  **Argument** = the actual value you pass in when you call it.
  Count the parameters by counting the names inside the `( )`.
- `return` hands a value back to the caller; `print` only shows text on screen.

---

## 3. Function Design Principles

**Scope — where a variable lives:**

| Type | Where it's created | Who can see it |
|------|--------------------|----------------|
| **Local** | inside a function | only that function, while it runs |
| **Global** | outside all functions | the whole file |

- A variable made inside a function is **local**. After the function ends it's
  gone — using it outside raises a `NameError`.

**Order of execution:**

- Writing `def my_function():` only **defines** the function. The indented body
  does **not** run until the function is **called**.
- So Python reads the `def` line, skips the body, keeps going, and only jumps
  *back into* the body at the moment of the call. Example order:

```python
x = 3                          # 1st
y = 5                          # 2nd
def sum_and_product(a, b):     # 3rd  (defined, not run yet)
    num_sum = a + b            # 4th  (runs only when called)
    num_prod = a * b           # 5th
    print(...)                 # 6th
sum_and_product(x, y)          # 7th  (the call triggers 4th–6th)
```

**Other good habits:** clear descriptive names, one job per function, and pass
input through **parameters** / get output through **`return`** instead of
leaning on global variables.

---

## 4. Modules

A **module** is a reusable program made up of definitions, statements, and
functions. You bring its tools into your program with `import`.

- **Python Standard Library** — built-in modules that come *with* Python
  (`math`, `random`, `datetime`, …). No install needed.
- **Python Package Index (PyPI)** — a repository of external packages and
  libraries built by the community that extend Python's functionality.
- **`pip`** is the tool used to install those external packages, e.g.
  `pip install pandas`. (`import` *uses* a module; `pip` *installs* one.)
- You **can** write your own modules — any `.py` file of functions can be
  imported into another file.

```python
import math                  # whole module
from datetime import date    # just one name from a module

print(math.sqrt(144))        # 12.0
print(date.today())          # today's date
```

---

## Learning objectives (from the syllabus)

By the end of this module I can:
- Understand the importance of modularity, reusability, and abstraction
- Design, create, and execute user-defined functions
- Understand and apply function design best practices
- Understand Python modules, including the role of `import` and `pip`
