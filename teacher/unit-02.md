# Unit 2: Classes, Iterators, Generators, Functions and Modules — Teacher Guide

## At a glance
**Hours:** 9 (nine 60-minute sessions). Run Sessions 2 to 9 in the computer lab if possible. Session 1 works in a classroom.

**Learning objectives**
1. Explain class, object, attribute, method and `self`, and why every Python 3 class is new-style.
2. Write classes with `__init__`, instance and class attributes, and instance methods.
3. Extend classes with inheritance, overriding and `super()`; use polymorphism and duck typing.
4. Use the exception class hierarchy and define a custom exception class.
5. Build iterators and generators, and choose between them.
6. Design functions with keyword-only parameters, `*args` and `**kwargs`.
7. Predict which variable a name refers to (LEGB, `global`, `nonlocal`).
8. Create a module and import it in different ways.

**Hardest ideas**
- **`self`.** Students see one argument in the call and two in the definition (2.4 misconception).
- **Object data or class data?** Reading looks in the object, then the class; assigning always writes in the object (2.3, Figure 2.5).
- **`yield` pauses a function.** In Python I, a function ran to its end in one go (2.9, Figure 2.11).

**Pacing: read this first.** These students have never met OOP, and Units 5 and 8 depend on it. So 2.1 to 2.6 get **six of the nine hours**. Topics 2.10 to 2.13 mostly extend Python I, Unit 5, so they move fast.

- **Checkpoint after Session 4.** Collect the exit ticket. If fewer than about two thirds of the class can write a small class with `__init__` and one method, repeat the activity with a new story at the start of Session 5. Find the time in the list below.
- **May be cut to reading:** "Other kinds of methods" (2.4), the MRO example (2.5), operator overloading (2.6), closures (2.13). Q13 asks for the types of inheritance, so keep that table.
- **Do not cut:** `self`, class attributes, `super()`, the exception tree (Unit 3 needs it), and `if __name__ == "__main__":`.

**Before Session 9: try the IDLE steps once on a Windows lab PC.** The steps in 2.14 (save `canteen.py` and `sale.py` in one folder, open `sale.py`, press F5, then type `import canteen as c` in the shell) come from reading IDLE's source code. They were **not tested on Windows**. Check that F5 prints `Subtotal: 250` and `With VAT: 282.5`, and that `c.with_vat(100)` then gives `113.0`. If it fails, use the Command Prompt way from the same topic: `cd` to the folder, then `python`.

**Language tip:** keep these on the board. *Instance = one object.* *Inherit = receive from a parent.* *Override = replace the parent's version.* *Raise = signal an error.* *Yield = give one value and wait.*

## Session plan

### Session 1 (60 min): The idea of a class (2.1, 2.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-7 | Retrieval starter: the 3 "Check yourself" questions | Before you start |
| 7-13 | Hook: three separate lists of names, prices and stock; delete one name and ask what breaks; Figure 2.1 | The big picture, 2.1 |
| 13-28 | Mini-lecture with the paper form (see "Common sticking points"): class, object, attribute, method; Figure 2.2; `type("momo")` live | 2.1 |
| 28-35 | Worked example "From a description to a class design": the class finds the nouns and verbs before you show the answer | 2.1 |
| 35-45 | "Your turn": design `Bus` in pairs, on paper, no code. Then 2.1 "Check yourself" Q2 | 2.1 |
| 45-55 | New-style classes, short: `Cup.__bases__`, Figure 2.3. "Old books write `(object)`; you do not need to" | 2.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Writing a class (2.3, first half)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.1 "Check yourself" Q1 | 2.1 |
| 5-20 | Type `book.py` together, line by line, **without** `fine_per_day`. Stop at `self.title = title`: "Which title is in the object?" | 2.3 |
| 20-30 | Act out `Book("Learning Python", 3)` with Figure 2.4: one student is Python, one is `__init__`, a card is the object | 2.3 |
| 30-38 | Break it on purpose: `Book()` and `b.author`; read the last line of each error | 2.3 |
| 38-55 | Pairs write a class `Student` with `name` and `roll`, make two objects, change one and print both. Then 2.3 "Check yourself" Q1 and Q2 | 2.3 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Shared data, and what self is (2.3, 2.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: write `__init__` for a class `Bus` with `seats`, from memory | 2.3 |
| 5-17 | Add `fine_per_day` to `book.py`; the `(2, 10, 10)` example; Figure 2.5 | 2.3 |
| 17-23 | ConcepTest 1: vote, pair discussion, re-vote | 2.3 |
| 23-33 | Worked example `member.py`; then the shared list `items = []` | 2.3 misconception |
| 33-42 | "Your turn": `MenuItem` with `vat` | 2.3 |
| 42-55 | One-method `Cup`: `c.fill("tea")` means `Cup.fill(c, "tea")`; then `__str__` | 2.4 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Methods that protect data (2.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.4 "Check yourself" Q1 | 2.4 |
| 5-20 | Worked example "A canteen wallet that cannot be overspent": run `wallet.py`, then follow `sita.buy("momo", 180)` on Figure 2.6; encapsulation | 2.4 |
| 20-26 | ConcepTest 2 | 2.4 |
| 26-51 | In-class activity: "From story to class" (see below) | 2.1 to 2.4 |
| 51-55 | `_balance` is a request, not a lock | 2.4 |
| 55-60 | Exit ticket, Session 4: **the checkpoint** | |

### Session 5 (60 min, lab): Inheritance (2.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.4 "Check yourself" Q2, or a repeat of the checkpoint | 2.4 |
| 5-20 | The empty `Student(Person)`, then `people.py`; Figure 2.7. For each call ask "Which class's code runs?" | 2.5 |
| 20-27 | Missing `super().__init__(name)`: show the AttributeError, then repair it | 2.5 misconception |
| 27-33 | ConcepTest 3 | 2.5 |
| 33-48 | "Your turn": `SavingsWallet`. Students add it at the bottom of `wallet.py` | 2.5 |
| 48-55 | "Is a" or "has a" (2.5 "Check yourself" Q2); the types table; search order on the interactive page "How Python finds a method" | 2.5 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): Polymorphism (2.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.5 "Check yourself" Q3 | 2.5 |
| 5-20 | `payments.py`, Figure 2.8; the same call, four answers; `Coupon` and duck typing | 2.6 |
| 20-32 | Pairs add `BankTransfer` (2.6 "Check yourself" Q2) and confirm that `checkout()` did not change | 2.6 |
| 32-42 | "Your turn": `Circle` and `Rectangle` | 2.6 |
| 42-50 | Operator overloading with `money.py`, as a demo only; no overloading by parameters | 2.6 |
| 50-55 | Exam preview: Q4, then read Q13 | Q4, Q13 |
| 55-60 | Exit ticket, Session 6 | |

### Session 7 (60 min, lab): Exception classes; iterators (2.7, 2.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: is a `Student` object also a `Person`? Now: is a `KeyError` also a `LookupError`? | 2.5, Figure 2.9 |
| 5-15 | Figure 2.9; `lookup.py`. Use only the small `try`/`except`; Unit 3 teaches the rest | 2.7 |
| 15-30 | Worked example `wallet_errors.py`; then "Your turn" `InvalidMarks` | 2.7 |
| 30-40 | `iter()` and `next()` by hand until StopIteration; Figure 2.10; the bookmark picture | 2.8 |
| 40-55 | `countdown.py`, then "Your turn" `Multiples` (finish at home) | 2.8 |
| 55-60 | Exit ticket, Session 7 | |

### Session 8 (60 min, lab): Generators; functions and parameters (2.9 to 2.11)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.8 "Check yourself" Q1 | 2.8 |
| 5-17 | `countdown()` with `yield`; students put a finger on the running line of `cook.py`; Figure 2.11; check on the interactive page "Generators that pause and go on" | 2.9 |
| 17-23 | ConcepTest 4 | 2.9 |
| 23-33 | `tokens.py`; a generator expression in `sum()`; "Your turn" `evens` | 2.9 |
| 33-42 | Functions are values: `actions.py`, Figure 2.12. "Buttons in Unit 5 need this" | 2.10 |
| 42-55 | The `*` mark with `bill()`; `passing.py`, Figure 2.13; "Your turn" `ticket` | 2.11 |
| 55-60 | Exit ticket, Session 8 | |

### Session 9 (60 min, lab): Variable arguments, scope, modules (2.12 to 2.14)
| Time | Activity | Notes section |
|---|---|---|
| 0-4 | Retrieval starter: 2.12 "Check yourself" Q1, from Python I memory | 2.12 |
| 4-15 | `mark_sheet.py`, Figure 2.14: a star *collects* in `def` and *spreads* in a call | 2.12 |
| 15-28 | Figure 2.15; predict `scope_demo.py`; pairs solve `puzzle.py` | 2.13 |
| 28-48 | Make `canteen.py` and `sale.py` in one folder; run both; `__name__`, Figure 2.16; the import forms | 2.14 |
| 48-55 | Pairs: list the errors in Q15 (the junior's `Room`); write the repair at home | Q15 |
| 55-60 | Exit ticket, Session 9; set the assignment | |

Session 9 is the fullest. If your lab hours are separate, move `shapes.py` ("Your turn", 2.14) and Q15 there.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** What does this print?
```python
class Bus:
    seats = 30

a, b = Bus(), Bus()
a.seats = 20
print(b.seats, Bus.seats)
```
A. `20 20`  B. `30 30`  C. `30 20`  D. an AttributeError
**Answer: B.** A: thinks `a.seats = 20` changes the shared value. C: thinks the class changes but `b` keeps an old copy. D: thinks `b` has no `seats` because there is no `__init__`.

**ConcepTest 2.** What does this print?
```python
class Wallet:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        balance = self.balance + amount

w = Wallet(100)
w.deposit(50)
print(w.balance)
```
A. `150`  B. `100`  C. `50`  D. a NameError
**Answer: B.** A: does not see that `balance` without `self.` is a local variable. C: thinks the method replaces the balance with the amount. D: thinks a local variable inside a method is not allowed.

**ConcepTest 3.** What does this print?
```python
class Person:
    def role(self):
        return "person"
    def show(self):
        print("I am a", self.role())

class Teacher(Person):
    def role(self):
        return "teacher"

Teacher().show()
```
A. `I am a person`  B. `I am a teacher`  C. both lines  D. an AttributeError
**Answer: B.** A: thinks code inside `Person` always calls `Person`'s methods; `self` is still the `Teacher` object. C: thinks overriding *adds* to the parent's version. D: thinks `Teacher` has no `show()`.

**ConcepTest 4.** What does this print, in order?
```python
def serve():
    print("start")
    yield "momo"
    print("end")

g = serve()
print("ready")
print(next(g))
```
A. `start`, `ready`, `momo`  B. `ready`, `start`, `momo`  C. `ready`, `start`, `momo`, `end`  D. `ready`, `momo`
**Answer: B.** A: thinks calling a generator function runs it (2.9 misconception). C: thinks the body runs to its end, as with `return` in a normal function. D: thinks `next()` gives the value without running the lines before `yield`.

## In-class activity
**"From story to class"** (25 min, Session 4, pairs)

Read the story aloud: *"A SIM card has an owner and a balance. A call costs Rs 2 a minute, and this rate is the same for every SIM. The owner can recharge. A call that costs more than the balance is refused."*

1. **Design on paper (6 min).** Class name, attributes, methods. Mark each attribute **O** (one per object) or **S** (shared). Do not let anyone type yet.
2. **Check with another pair (3 min).** Disagreement about the rate is the point of the task: it is S.
3. **Write it (12 min)** in four small steps, running after each: `__init__`; `recharge`; `call`, which returns True or False; `__str__`.
4. **Test (4 min)** with the five prints below.

Expected program and output:

```python
# sim.py - one prepaid SIM card
class Sim:
    rate = 2                       # Rs per minute, the same for all SIMs

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def recharge(self, amount):
        self.balance += amount

    def call(self, minutes):
        cost = minutes * self.rate
        if cost > self.balance:
            return False
        self.balance -= cost
        return True

    def __str__(self):
        return f"{self.owner}: Rs {self.balance}"

sita = Sim("Sita", 50)
ram = Sim("Ram")
print(sita.call(10), ram.call(10))
ram.recharge(100)
print(ram.call(10))
print(sita)
print(ram)
```

```text
True False
True
Sita: Rs 30
Ram: Rs 80
```

Fast pairs: add `minutes_left()`. For a repeat in Session 5, change the story to a bus card or a water tank.

## Exit ticket
**Session 1**
1. A bank has 2,000 accounts. How many `Account` classes does it need? How many objects? *(1; 2,000)*
2. "A hotel room has a number and a price. A guest can book it." Name one attribute and one method.

**Session 2**
1. When does `__init__` run? *(when an object is created)*
2. What is wrong with `name = name` inside `__init__`? *(nothing is stored in the object)*

**Session 3**
1. All canteen items share one VAT rate. Is it a class or an instance attribute? *(class)*
2. Write `t.fill("milk")` as a call through the class `Cup`. *(`Cup.fill(t, "milk")`)*

**Session 4 (checkpoint)**
1. Write a class `Tank` with `litres`, and a method `use(n)` that subtracts `n` only if there is enough. *(look for `self` in four places: both headers, `self.litres` in `__init__`, `self.litres` in `use`)*
2. Why is a method safer than changing `litres` directly?

**Session 5**
1. A child class has its own `__init__`. Which line keeps the parent's data? *(`super().__init__(...)`)*
2. A bus and its driver: inherit or store? *(store; "has a")*

**Session 6**
1. What must an object have so that `checkout()` accepts it? *(`name` and `fee()`)*
2. What happens if one class has two methods named `total`? *(the second replaces the first)*

**Session 7**
1. Does `except LookupError` catch an IndexError? Why? *(yes; it is a child)*
2. What does `next()` do after the last item? *(raises StopIteration)*

**Session 8**
1. State one difference between `return` and `yield`.
2. For `def bill(amount, *, discount=0)`, correct the call `bill(1000, 100)`. *(`bill(1000, discount=100)`)*

**Session 9**
1. In `def f(a, *b)`, what is `b` in `f(1, 2, 3)`? *(`(2, 3)`)*
2. When does the code under `if __name__ == "__main__":` run?

## Common sticking points
- **Class or object? Use a real form.** Bring a blank college admission form and two filled copies. Blank form = class; filled copies = objects; the boxes = attributes. Then ask, "What is the name on the blank form?" There is none: that is why `Book.title` has no meaning.
- **`self`.** Say "my". `self.balance` is "*my* balance"; `sita.buy()` tells the object sita to use *her* balance. In the first week, make students read every `self.` aloud as "my".
- **"Takes 1 positional argument but 2 were given."** Students count their own arguments and think Python is wrong. Write the hidden form on the board: `Wallet.deposit(w, 500)`. Two values, so two parameters.
- **`__init__` written with single underscores, or as `__int__`.** Python gives no error at the class; the failure comes later, when arguments are passed. If someone gets `Wallet() takes no arguments`, check this spelling first.
- **Forgetting the brackets.** `b = Book` gives the class a second name; `b = Book("Muna Madan")` makes an object. The same idea returns in 2.10 with `f` and `f()`.
- **The shared list.** Compare it with one notice board for the whole hostel against a notebook for each student. `append()` writes on the notice board.
- **Too many underscores in one week.** Keep a wall table with two columns, "I write" and "Python calls": `Book(...)` / `__init__`, `print(b)` / `__str__`, `a + b` / `__add__`, `next(x)` / `__next__`.
- **`yield`.** Compare with a tea seller who makes one cup when you ask, not a hundred in the morning. `cook.py` shows it: nothing is cooked until the loop asks.
- **`ModuleNotFoundError: No module named 'canteen'`.** Usually the two files are in different folders, or the file was saved as `canteen.py.txt` on a PC that hides extensions. Remind the class of the file-name warning from Unit 1: a file called `random.py` hides the real module (2.14 misconception).
- **"Why a class, when a dictionary works?"** A fair question for a 10-line script. Show `wallet.py` again: a dictionary cannot refuse a bad payment.

## Assignment idea
**"College library"** (take-home or lab, 2 weeks)
Write a module `college_books.py` with a class `Book` (title, copies), a child class `ReferenceBook` that may never be lent, and a custom exception `NotAvailable`. `lend()` raises `NotAvailable` when no copy is left or the book is a reference book. Add a generator `available(books)` that yields the titles with at least one copy. Put a small test under `if __name__ == "__main__":`. A second file, `desk.py`, imports the module, lends three books and handles the exception.
- Submit both files and the output of each when run directly.
- In 80-120 words: which data are class attributes and which are instance attributes, and where does your program use polymorphism?

**Rubric (10 marks):** `Book` with correct `__init__` and methods (2); child class with overriding (2); custom exception raised and caught (2); generator (1); module and import with the `__name__` test (2); explanation (1).
