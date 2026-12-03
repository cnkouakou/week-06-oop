# Week 6 — OOP and Pythonic Code

This week you model real things with classes — and finish with the week's deliverable, a working library system. Each exercise has its own file.

## Exercise 1 — BankAccount (file: `bank.py`)

Complete the `BankAccount` class: deposit and withdraw (rejecting bad amounts with `ValueError`), a read-only `balance`, and a `history` of `("deposit", amount)` / `("withdraw", amount)` tuples. The class docstring in `bank.py` is the full specification.

## Exercise 2 — Shape hierarchy (file: `shapes.py`)

Complete `Circle` and `Rectangle`, both subclasses of `Shape`, each with an `area()` method. Constructors reject zero or negative dimensions with `ValueError`. The base class's `area()` stays unimplemented — that is deliberate.

## Exercise 3 — A @timer decorator (file: `timing.py`)

Complete the `timer` decorator: it prints how long a call took, keeps the function's name, and — most importantly — returns exactly what the wrapped function returns.

## Exercise 4 — A lazy line reader (file: `readers.py`)

Complete `read_lines(path)` as a **generator** that yields a file's lines one at a time, without their trailing newlines. It must stay lazy: no reading the whole file into a list, so it would work on a file too large for memory.

## Deliverable — Library mini-system (file: `library.py`)

Complete the three classes that make up a small library system:

- `Book(title, author)` — with an `is_available` flag.
- `Member(name)` — with a `borrowed` list.
- `Library` — `add_book`, `register_member`, a case-insensitive `search` over titles and authors, `checkout` (which refuses unknown titles and books already out), and `return_book`.

The docstrings in `library.py` define the exact behavior, including which errors to raise.

## Run the self-check tests

From this week's folder:

```
python -m pytest
```

All tests should pass when the exercises are complete.

## Submit

Push your work to your copy of this week's repository before the next session.
