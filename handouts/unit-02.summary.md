# Unit 2: Classes, Iterators, Generators, Functions and Modules — Summary

## Big ideas

- A **class** is a blueprint; an **object** is one instance of it, with its own data and the methods of its class. In Python 3 every class is **new-style**: it has `object` at its root.
- `__init__` sets up each new object; `self` is the object itself, so `obj.method(x)` means `Class.method(obj, x)`. Instance attributes belong to one object; class attributes are **shared**.
- A child class **inherits** from its parent, **overrides** what must differ, and reaches the parent's version with `super()`. **Polymorphism**: one call, each class answers its own way; **duck typing**: only the method must exist.
- Exceptions are **classes** in an inheritance tree, so `except Parent` catches every child. Iterators give one item per `next()`; a function with `yield` makes one (a **generator**).
- Functions are values. `*` and `**` collect or spread arguments; names are found by **LEGB**. A **module** is an importable `.py` file; `if __name__ == "__main__":` protects its test code.

## Key terms

| Term | Meaning |
|----------------------|------------------------------------------------------------|
| Attribute / method | data of an object / a function of an object, called with a dot |
| Instance / class attribute | `self.x` in one object / written in the class body, shared |
| Encapsulation | data and its methods together; data changed only through methods |
| Inheritance / overriding | building a class from a parent / a child redefines a parent's method |
| Polymorphism / duck typing | one call, many classes / Python checks the method, not the class |
| Custom exception | an exception class you write by inheriting from `Exception` |
| Iterator / iterable | gives items through `next()` / something `iter()` can get an iterator from |
| Generator / `yield` | an iterator made by a function with `yield` / give one value and pause |
| Keyword-only parameter | a parameter after `*`, given only as `name=value` |
| LEGB | the search order Local, Enclosing, Global, Built-in |
| Module | a `.py` file whose names other programs can import |

## Algorithms and code at a glance

- **Class:** `class Book:` · `fine_per_day = 5` (shared) · `def __init__(self, title, copies=1): self.title = title`. Reading looks in the object, then the class; assigning writes in the object.
- **Methods that protect data:** `pay()` returns False if `amount > self.balance`; `buy()` calls `self.pay(price)`. Sita 200 − 180 → `Rs 20.00`. `__str__` returns the text `print()` shows.
- **Inheritance:** `class Student(Person):` · `super().__init__(name, phone)`, then `self.roll = roll`.
- **Polymorphism:** `checkout(method, 500)` → Cash 500.00, Card 510.00, Phone wallet 505.00, Coupon 450.00, with no `if` chain.
- **Custom exceptions:** `class WalletError(Exception)`, `class LowBalance(WalletError)`; `raise LowBalance(amount, balance)`; catch the child before the parent.
- **Iterator / generator:** `__iter__` returns `self`; `__next__` gives the next item or raises `StopIteration`. A `yield` function does the same in fewer lines; `sum(n * n for n in range(1, 5))` → 30.
- **Parameters and scope:** `bill(1000, discount=100)` for `def bill(amount, *, discount=0)`; `mark_sheet("Gita", *scores, **info)` spreads. `nonlocal x` / `global x` change the outer / file's `x`.
- **Module:** `import canteen` → `canteen.subtotal("momo", "tea", "tea")` = 250, `with_vat(250)` = 282.5; also `import canteen as c`, `from canteen import with_vat`.

## Mistakes to avoid

- `title = title` in `__init__` stores nothing; write `self.title = title`. A missing `self` in `def deposit(amount)` gives "takes 1 positional argument but 2 were given".
- A list in the class body (`items = []`) is one list for **all** objects; create it in `__init__`.
- A child's own `__init__` replaces the parent's: call `super().__init__(...)`, or the parent's attributes are missing.
- Two methods with one name: the second replaces the first. A custom exception from `BaseException` escapes `except Exception`.
- Calling a generator function runs nothing until the first `next()`. Never name your file `random.py`: it hides the real module.

## Exam checklist

- I can define class, object, `self`, `__init__`, new-style class; write `odds(n)`; fix `class Team: players = []`. *(2 marks)*
- I can compare instance and class attributes with a program; explain custom exceptions and the exception tree; explain LEGB with `global` and `nonlocal`; and create a module with three ways to import it. *(5 marks)*
- I can explain inheritance (types, overriding, `super()`, polymorphism) with `Employee`, and iterators vs generators with the iterator protocol. *(10 marks)*
- I can find every error in a buggy class (`Room`), judge it, and fix it with a custom exception and a child class. *(10 marks)*
