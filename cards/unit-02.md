# Unit 2: Classes, Iterators, Generators, Functions and Modules — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 2.1–2.2 Classes, objects, new-style | 60 min | Easy | "a class and an object are the same" | Design a class from a story, on paper |
| 2.3 Creating classes | 90 min | Medium | object data or class data; the shared list | `MenuItem` with a shared VAT rate |
| 2.4 Instance methods and self | 90 min | Hard | one argument in the call, two in the `def` | `Bus` that protects its seat count |
| 2.5 Inheritance | 60 min | Medium | forgetting `super().__init__()` | `SavingsWallet(Wallet)` |
| 2.6 Polymorphism | 60 min | Medium | expecting Java-style overloading | `Circle` and `Rectangle` in one loop |
| 2.7 Exception classes | 30 min | Medium | `except` order; inheriting from `BaseException` | `InvalidMarks(ValueError)` |
| 2.8 Iterators | 30 min | Medium | "a list is an iterator" | `Multiples(n, limit)` iterator |
| 2.9 Generators | 30 min | Hard | "calling a generator function runs it" | `evens(limit)` and a generator expression |
| 2.10–2.11 Functions as values; parameters | 30 min | Easy | `f` versus `f()`; the bare `*` | `ticket()` with keyword-only parameters |
| 2.12 Variable arguments | 15 min | Medium | passing a list straight to `*args` | `order(customer, *items, **prices)` |
| 2.13 Scope of a function | 15 min | Hard | `nonlocal` versus `global` | Predict `puzzle.py` |
| 2.14 Create a module | 30 min | Easy | `ModuleNotFoundError`; the `__name__` test | `shapes.py` and `paint.py` |

**Needs from before:** Python I, Unit 5 (functions, defaults, first look at `*args`, LEGB, aliasing) and Unit 6 (dictionaries, `zip()`); Unit 1 (methods, f-strings, tracebacks, `for` loops). **Sets up:** Unit 3 (the exception tree, full `try`/`except`), Unit 4 (default and variable arguments again, collection classes), Unit 5 (windows and buttons are objects; a button gets a function), Unit 8 (threads by inheritance; Django classes).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1–2.2 Classes, objects, new-style

*60 min · Session 1 · Easy*

::: keyidea
A class is the plan; an object is one thing built from it, with its own data and the methods of its class. In Python 3 every class is new-style, because every class has `object` at its root.
:::

**Open with.** Three separate lists of names, prices and stock. Delete one name and ask what breaks: momo now has the price of tea. Then hold up a blank admission form and two filled copies. Blank form = class; filled copies = objects; boxes = attributes. "What is the name on the blank form?" None: that is why `Book.title` has no meaning.

**Board example.** Run `type("momo")`: `str` is a class, `"momo"` an object, `upper()` a method. Then the library story: the thing (`Book`) is the class, nouns (title, copies) are attributes, verbs (borrow, return) are methods. Last 10 minutes: `Cup.__bases__` and `Plate.__bases__` both show `object` (Figure 2.3).

**Ask the class.**

1. "A college has 500 students. How many `Student` classes and objects?" → **one class, 500 objects**. "500 classes" means they think each student needs a new plan.
2. "In `marks = [70, 80]`, name the class, the object and a method." → **`list`; the list `[70, 80]`; `append()`**. Missing the class shows they have not seen that built-in types are classes.
3. "You find `class Bill(object):`. Must you change it for Python 3?" → **No; it means the same as `class Bill:`**. "Yes" means they believe old websites.

::: misconception
"Without `(object)`, my class is old-style." True only in Python 2. Say once: "Old books write `(object)`; you do not need to." Then move on; do not spend time on Python 2.
:::

**Check before moving on.** "A hotel room has a number and a price. A guest can book it. Name one attribute and one method." (number or price; book)

**Assign.**

- **Easy:** Practice Q1, Q3.
- **Core:** Design `Bus` on paper (route, seats; book seats, ask free seats). *Rubric: class named (1), attributes from nouns (2), methods from verbs (2).*
- **Stretch:** Explain why free seats need not be stored as an attribute.

**Use.** Notes 2.1, 2.2, Figures 2.1–2.3, the four OOP ideas table · Exam: Q1, Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.3 Creating classes

*90 min · Sessions 2–3 · Medium*

::: keyidea
`__init__` stores each object's own data through `self`; names in the class body are shared by every object. Reading looks in the object, then the class; assigning always writes in the object.
:::

**Open with.** Type `book.py` together, line by line, first without `fine_per_day`. Stop at `self.title = title`: "Which `title` is in the object?" Then act out `Book("Learning Python", 3)` with Figure 2.4: one student is Python, one is `__init__`, a card is the object.

**Board example.** Break it on purpose: `Book()` gives a TypeError (missing `title`); `b.author` gives an AttributeError. Session 3: add `fine_per_day = 5`, then `Book.fine_per_day = 10` → `(10, 10)`; `b1.fine_per_day = 2` → `(2, 10, 10)`. Draw Figure 2.5. Then `member.py`: `Member.total += 1` gives 1, 2, 3.

**Ask the class.**

1. ConcepTest 1: `Bus.seats = 30`; `a.seats = 20`; `print(b.seats, Bus.seats)` → **`30 30`**. `20 20`: thinks the assignment changed the shared value. AttributeError: thinks `b` has no `seats` without `__init__`.
2. "What is wrong with `title = title` in `__init__`?" → **nothing is stored in the object**; `b.title` later fails.
3. "Why not `self.total += 1` in `Member`?" → **it writes a new instance attribute; `Member.total` stays 0**.

::: misconception
"A list in the class body is each object's own list." It is one list for everyone. Picture one hostel notice board against a notebook per student: `append()` writes on the notice board. Fix: `self.items = []` in `__init__`.
:::

**Check before moving on.** "All canteen items share one VAT rate. Class or instance attribute?" (class)

**Assign.**

- **Easy:** Practice Q2, Q8.
- **Core:** `MenuItem` with `name`, `price` and class attribute `vat = 0.13`; print momo (Rs 180) and tea (Rs 35) with VAT, 2 decimals. *Rubric: `vat` in class body (2), `__init__` with `self` (2), correct prices (1).*
- **Stretch:** Practice Q9: a class using both kinds of attribute, with output.

**Use.** Notes 2.3, Figures 2.4, 2.5, instance vs class attribute table · Exam: Q2, Q8, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4 Instance methods and self

*90 min · Sessions 3–4 · Hard (the checkpoint topic)*

::: keyidea
In `obj.method(x)`, Python passes `obj` as `self`. Inside the class, reach every attribute and every other method through `self`.
:::

**Open with.** "Anyone can write `wallet.balance = wallet.balance - 500` with Rs 100 left. How can an object protect its data?" Teach students to read every `self.` aloud as "my": `self.balance` is "*my* balance".

**Board example.** One-method `Cup`: `c.fill("tea")` means `Cup.fill(c, "tea")`. Add `__str__`, which must *return* a string. Then run `wallet.py` and follow `sita.buy("momo", 180)` on Figure 2.6: `buy` calls `self.pay(price)`. Output ends `Sita: Rs 20.00`, `Ram: Rs 320.00`. Every payment goes through `pay()`: encapsulation.

**Ask the class.**

1. ConcepTest 2: `deposit` does `balance = self.balance + amount`; `w = Wallet(100)`; `w.deposit(50)`; `print(w.balance)` → **`100`**. `150`: they miss that `balance` without `self.` is local.
2. "Rewrite `ram.deposit(500)` through the class." → **`Wallet.deposit(ram, 500)`**. Hesitation means `self` is still magic.
3. "Is `self._balance` safe from outside?" → **No; one underscore is a request, not a lock**.

::: misconception
"It says I gave 2 arguments, but I gave 1." The object is the extra one; `self` is missing from the `def`. Write the hidden form on the board: `Wallet.deposit(w, 500)`. Two values, two parameters. If someone sees `Wallet() takes no arguments`, check for `__int__` or single underscores.
:::

**In-class activity (25 min, pairs).** "From story to class": a SIM card with owner, balance and a shared rate of Rs 2 a minute. Design on paper, marking attributes O or S (the rate is S); write `__init__`, `recharge`, `call`, `__str__`, running after each. Expected: `True False`, `True`, `Sita: Rs 30`, `Ram: Rs 80`.

**Check before moving on.** Checkpoint: "Write `Tank` with `litres` and `use(n)` that subtracts only if there is enough." (`self` in both headers, `self.litres` in `__init__` and in `use`)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** `Bus` with `seats`, `booked = 0`, `free()` and `book(n)` returning True or False; book 28 of 30, then try 5. *Rubric: `free()` (1), `book` uses `self.free()` (2), correct True/False (2).*
- **Stretch:** Practice Q15(a): find every error in the junior's `Room` class.

**Use.** Notes 2.4, Figure 2.6 · Exam: Q2, Q15.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.5 Inheritance

*60 min · Session 5 · Medium*

::: keyidea
A child class inherits everything from its parent, overrides what must differ, and uses `super()` to reuse the parent's version.
:::

**Open with.** Students and teachers both have a name and phone and both introduce themselves. Copying means fixing every mistake twice. Show the empty `class Student(Person): pass`, then `Student().greet()` gives `'Namaste'`.

**Board example.** Run `people.py` with Figure 2.7. For each call ask "Which class's code runs?" `s.introduce()` → `I am Sita, roll 12` (extends with `super()`); `t.introduce()` replaces it; `contact()` is written once in `Person`. `isinstance(s, Person), isinstance(s, Teacher)` → `True False`. Python looks in the object's class first, then up to the parent, up to `object`.

**Ask the class.**

1. ConcepTest 3: `Person.show()` prints `self.role()`; `Teacher` overrides `role`; `Teacher().show()` → **`I am a teacher`**. `I am a person`: thinks code in `Person` always calls `Person`'s methods; `self` is still the `Teacher`.
2. "A bus and its driver: inherit or store?" → **store; "has a"**. "Inherit" means they inherit whenever two classes are related.
3. "What would `s.introduce()` print if `Student` had no `introduce()`?" → **`I am Sita`**.

::: misconception
"The parent's `__init__` always runs by itself." Only if the child has none. Show the AttributeError for `Student("Sita", 12).name`, then repair it live with `super().__init__(name)`.
:::

**Check before moving on.** "A child has its own `__init__`. Which line keeps the parent's data?" (`super().__init__(...)`)

**Assign.**

- **Easy:** 2.5 "Check yourself" question 2 (car and engine; savings account and account).
- **Core:** `SavingsWallet(Wallet)` with `rate` in percent and `add_interest()`; Rs 1,000 at 5%, print it. *Rubric: correct parent in brackets (1), `super().__init__` (2), `add_interest` (1), printed result (1).*
- **Stretch:** In the `Assistant` example, put `pass` in place of `Student.role()`; predict the result and the search order, then check on the page.

**Use.** Notes 2.5, Figure 2.7, types of inheritance table (keep it: Q13 asks for it) · Interactive: How Python finds a method · Exam: Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.6 Polymorphism

*60 min · Session 6 · Medium*

::: keyidea
Polymorphism lets one call work on many classes: each object answers with its own version, and Python cares only that the method exists (duck typing).
:::

**Open with.** At the canteen you pay by cash, card or phone wallet. The cashier says one word, "Pay!", and each method does it differently. Recall `len("momo")` and `len([1, 2])`; `2 + 3` and `"2" + "3"`.

**Board example.** Run `payments.py` with Figure 2.8. One line, `method.fee(amount)`, gives `Rs 500.00`, `510.00`, `505.00`, `450.00`. `checkout()` has no `if` chain. `Coupon` is not a `Payment`, yet works: it has `name` and `fee()`. Then demo only: `money.py`, where `momo + tea` gives `Rs 216.25` through `__add__`.

**Ask the class.**

1. "What must an object have so that `checkout()` accepts it?" → **`name` and `fee()`**. "It must be a `Payment`" means duck typing has not landed.
2. "We add `BankTransfer` with a fee of Rs 10. What changes in `checkout()`?" → **nothing; write one new class**.
3. "Which special method makes `len(playlist)` work?" → **`__len__`**.

::: misconception
"Two methods with one name and different parameters: Python picks one." That is Java's method overloading. In Python the second definition replaces the first: `Bill().total(180)` fails with "missing 1 required positional argument: 'b'". Use a default (`b=0`) or `*args`.
:::

**Check before moving on.** "What happens if one class has two methods named `total`?" (the second replaces the first)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** `Circle` (area 3.14 × r × r) and `Rectangle`, each with `area()`; total area of `Circle(10)` and `Rectangle(4, 5)` in one loop. *Rubric: two classes, no parent (2), same method name (1), one loop (1), correct total (1).*
- **Stretch:** Pairs add `BankTransfer` and show `checkout()` unchanged; then read Practice Q13.

**Use.** Notes 2.6, Figure 2.8, overriding / overloading / duck typing table · Exam: Q4, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.7 Exception classes

*30 min · Session 7 · Medium*

::: keyidea
Exceptions are objects of classes in an inheritance tree: `except Parent` also catches every child. Your own exception is a class that inherits from `Exception`.
:::

**Open with.** Retrieval: "Is a `Student` also a `Person`?" Now: "Is a `KeyError` also a `LookupError`?" In 2.4, `pay()` returned False, but a caller who ignores it still hands over the momo. A failed `int("abc")` cannot be ignored.

**Board example.** Draw Figure 2.9 (`BaseException` → `Exception` → `LookupError` → `IndexError`, `KeyError`; `KeyboardInterrupt` outside `Exception`). Run `lookup.py`: `except LookupError` catches both children. Use only the small `try`/`except`; Unit 3 teaches the rest. Then `wallet_errors.py`: `WalletError` parent, `BadAmount` and `LowBalance` children; output `Left: 40`, `Wallet problem: amount must be above 0`, `Please add Rs 80`, then an uncaught traceback.

**Ask the class.**

1. "Does `except LookupError` catch an IndexError?" → **Yes; it is a child**. "No" means they match class names exactly, not by inheritance.
2. "Does `except ArithmeticError` catch `10 / 0`?" → **Yes; `ZeroDivisionError` is its child**.
3. "What goes wrong if `except WalletError` comes before `except LowBalance`?" → **the parent catches it first; the `LowBalance` branch never runs**.

::: misconception
"A custom exception should inherit from `BaseException`, the top." Then `except Exception` would not catch it. Inherit from `Exception`, or a fitting child such as `ValueError`.
:::

**Check before moving on.** "Give one advantage of raising `LowBalance` over returning False." (nobody can ignore it; it stops the program unless caught)

**Assign.**

- **Easy:** 2.7 "Check yourself" questions 1 and 2.
- **Core:** `InvalidMarks(ValueError)`; `check(marks)` raises it with `marks must be 0 to 100`; test 75 and 120 with `except ValueError as e`. *Rubric: class (1), raise with message (2), loop catches it (1), explains why (1).*
- **Stretch:** Practice Q10 (`AgeError` for `" 15 "`).

**Use.** Notes 2.7, Figure 2.9 · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.8 Iterators

*30 min · Session 7 · Medium*

::: keyidea
A `for` loop calls `iter()` once and `next()` repeatedly until `StopIteration`. Any class with `__iter__` and `__next__` can be looped over.
:::

**Open with.** A book is an iterable; your bookmark is the iterator. Several readers can each have a bookmark in one book. Students met an iterator in Python I already: `zip()`.

**Board example.** By hand in the shell: `it = iter(["momo", "tea"])`, `next(it)` twice, the third raises `StopIteration`; `next(orders)` gives `TypeError: 'list' object is not an iterator`. Draw Figure 2.10. Then `countdown.py`: `__iter__` returns `self`; `__next__` checks the end, saves the value, moves on. Output `3 2 1`, then `Again: []`, then `New object: [3, 2, 1]`.

**Ask the class.**

1. "What does `next()` do after the last item?" → **raises `StopIteration`**. "Returns `None`" means they guess from functions.
2. "`it = iter("tea")`. Three `next(it)` calls give? The fourth?" → **`'t'`, `'e'`, `'a'`; StopIteration**.
3. "Why does `list(c)` give `[]` after the loop?" → **an iterator goes forward only; `c` is used up**.

::: misconception
"A list is an iterator, because I can loop over it." A list is an *iterable*: it has no memory of a place. The loop asks for a new iterator each time, which is why two nested loops over one list work.
:::

**Check before moving on.** "What goes wrong if `__next__` never raises `StopIteration`?" (the loop never ends)

**Assign.**

- **Easy:** 2.8 "Check yourself" questions 1 and 3.
- **Core:** `Multiples(n, limit)` giving n, 2n, … up to `limit`; print `list(Multiples(7, 30))`. *Rubric: `__init__` stores state (1), `__iter__` returns self (1), `__next__` stops correctly (2), output (1).* Finish at home.
- **Stretch:** The iterator half of Practice Q14 (squares of 1 to n).

**Use.** Notes 2.8, Figure 2.10, iterable vs iterator table · Exam: Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.9 Generators

*30 min · Session 8 · Hard*

::: keyidea
A function with `yield` returns a generator: an iterator that computes one value at a time and pauses in between.
:::

**Open with.** A tea seller makes one cup when you ask, not a hundred in the morning. `Countdown` needed three methods; the generator `countdown(start)` does it in four lines.

**Board example.** Run `cook.py`. Students put a finger on the running line. Output: `Nothing cooked yet`, `cooking momo`, `Serve momo`, `cooking thukpa`, `Serve thukpa`, `kitchen closed`. Draw Figure 2.11: the loop and the generator take turns. Then `tokens.py`: an endless `while True` is safe because it pauses at `yield`; `break` is needed. Finish with `sum(n * n for n in range(1, 5))` → `30`.

**Ask the class.**

1. ConcepTest 4: `serve()` prints `start`, yields `"momo"`, prints `end`; `g = serve()`; `print("ready")`; `print(next(g))` → **`ready`, `start`, `momo`**. `start` first: thinks calling runs it. Ending with `end`: thinks the body runs to its end.
2. "After `g = countdown(3)`, `list(g)` twice?" → **`[3, 2, 1]`, then `[]`**.
3. "Two million marks, only the sum: list or generator?" → **generator; one item in memory at a time**.

::: misconception
"Calling a generator function runs it." `cook()` alone prints nothing; it only builds the generator. The body starts at the first `next()`, which `for` or `list()` calls for you. Show it on the interactive page.
:::

**Check before moving on.** "State one difference between `return` and `yield`." (`return` ends the function; `yield` pauses it and keeps local variables)

**Assign.**

- **Easy:** Practice Q5 (`odds(n)`).
- **Core:** `evens(limit)` yielding 2, 4, … up to `limit`; print `list(evens(10))`, then the sum of their squares with a generator expression. *Rubric: generator with `while` (2), correct list (1), generator expression in `sum()` (2).*
- **Stretch:** Practice Q14: iterator class and generator for squares, compared, in aligned columns.

**Use.** Notes 2.9, Figure 2.11, `return` vs `yield` table · Interactive: Generators that pause and go on · Exam: Q5, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.10–2.11 Functions as values; parameters

*30 min · Session 8 · Easy (mostly Python I, Unit 5)*

::: keyidea
A function name without brackets is a value you can store and pass; brackets call it. `*` forces later parameters to be given by name, and a parameter is a new name for the caller's own object.
:::

**Open with.** "Someone calls `bill(1000, 100, 13)`. Is 100 a discount or a delivery charge?" Then: "Buttons in Unit 5 need functions as values."

**Board example.** `actions.py`: `{"+": add, "-": subtract}` stores functions; `apply(actions[symbol], 500, 180)` gives `680` and `320` (Figure 2.12). Then `def bill(amount, *, discount=0, delivery=0)`: `bill(1000, discount=100)` → `900`; `bill(1000, 100)` → TypeError. Then `passing.py` with Figure 2.13: `append()` changes the caller's list; `=` moves only the local name.

**Ask the class.**

1. "For `def bill(amount, *, discount=0)`, correct `bill(1000, 100)`." → **`bill(1000, discount=100)`**. Passing a value for `*` means they think it is a parameter.
2. "`x = bill`. What does `x(3)` do?" → **calls `bill(3)`**; `x` is a second name for the function.
3. "`def double(n): n = n * 2`. After `x = 5; double(x)`, what is `x`?" → **5; return the new value instead**.

::: misconception
"`f` and `f()` mean the same." Link it to `b = Book` versus `b = Book("Muna Madan")`. Writing `add()` in the dictionary would call it with no arguments and fail.
:::

**Check before moving on.** "For `def f(a, /, b, *, c)`, does `f(a=1, b=2, c=3)` work?" (No; `a` is positional-only)

**Assign.**

- **Easy:** Add `multiply` under `"x"` to `actions.py` and print `500 x 3`.
- **Core:** `ticket(route, *, seats=1, student=False)`: Rs 50 a seat, half for students; 2 student seats to Patan; predict `ticket("Patan", 2)`. *Rubric: keyword-only signature (2), correct cost (2), prediction (1).*
- **Stretch:** 2.11 "Check yourself" question 1: which of three calls to `f(a, /, b, *, c)` work, and why.

**Use.** Notes 2.10, 2.11, Figures 2.12, 2.13, parameter kinds table · Exam: (none directly).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.12 Variable arguments

*15 min · Session 9 · Medium*

::: keyidea
In a definition, `*` and `**` collect extra arguments into a tuple and a dictionary. In a call, they spread a sequence or dictionary into separate arguments.
:::

**Open with.** Retrieval from Python I: `print()` takes one value or twenty; `max(3, 9)` and `max(3, 9, 4)` both work. How do you write such a function, and pass a whole list to it?

**Board example.** Figure 2.14: a star *collects* in `def`, *spreads* in a call. Run `mark_sheet.py`: `mark_sheet("Ram", 35, 41, full=50, year=1, section="B")` puts 35, 41 in the tuple `marks`, `full` is keyword-only, and `year`, `section` go into `details`. The last call `mark_sheet("Gita", *scores, **info)` spreads both. Order in a definition: ordinary, `*args`, keyword-only, `**kwargs`.

**Ask the class.**

1. "In `def f(a, *b)`, what is `b` in `f(1, 2, 3)`?" → **`(2, 3)`**. A list answer means they missed that it is a tuple.
2. "For `def f(a, *args, **kwargs)`, what is `kwargs` in `f(1, 2, 3, x=4)`?" → **`{'x': 4}`**.
3. "Why does `print(*nums)` show `4 9 2` but `print(nums)` show `[4, 9, 2]`?" → **the star spreads the list into three arguments**.

::: misconception
"I can pass a list straight to `*args`." `total([180, 35])` gives one argument: `args` is `([180, 35],)`, a tuple holding one list. Spread it: `total(*[180, 35])`.
:::

**Check before moving on.** "What happens in `mark_sheet("Anil")`?" (`marks` is empty, so `len(marks)` is 0 and the percent divides by zero)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** `order(customer, *items, **prices)` printing the total; Hari orders one momo and two teas with `**menu`. *Rubric: correct signature (2), lookup in `prices` (2), correct call and total (1).*
- **Stretch:** Explain how `Student(Person)` uses `*args, **kwargs` to pass arguments on without knowing the parent's parameters.

**Use.** Notes 2.12, Figure 2.14 · Exam: Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.13 Scope of a function

*15 min · Session 9 · Hard*

::: keyidea
Python searches Local, Enclosing, Global, Built-in. Assignment creates a local name unless `nonlocal` or `global` says otherwise.
:::

**Open with.** "Ten functions all use the name `total`. Why do they not disturb each other, and what if one *wants* to change an outer `total`?" Draw Figure 2.15 as nested boxes: Built-in around Global around Enclosing around Local.

**Board example.** Students predict `scope_demo.py` before you run it: `1: enclosing`, `2: changed by nonlocal`, `3: changed by nonlocal`, `4: changed by global`. Line 3 is the surprise: `use_global()` changed the file's `x`, but `print` in `outer` finds its own `x` first. Python decides what is local before the function runs, which is why `count += 1` without `global` gives UnboundLocalError.

**Ask the class.**

1. "`sum = 0` at the top, later `sum([1, 2])`. What happens?" → **TypeError: 'int' object is not callable**; global `sum` is found before the built-in. Use another name.
2. "Remove `nonlocal count` from `make_counter()`. What breaks?" → **UnboundLocalError**: `count` becomes local and is read before it has a value.
3. "After `for i in range(3): pass`, does `i` exist?" → **Yes, it is 2**. "No" is the C-style block scope belief.

::: misconception
"`if` and `for` blocks have their own scope." In Python only functions make a new scope. Also: methods do not see class-body names directly, which is why it is `self.balance` or `Member.total`.
:::

**Check before moving on.** "Why is passing a value in and returning a result better than `global`?" (the function depends only on its arguments, so it is easy to test and reuse)

**Assign.**

- **Easy:** 2.13 "Check yourself" question 1.
- **Core:** Pairs predict `puzzle.py`, listing which `n` is local, enclosing and global. *Rubric: scopes named (2), `30 1` (2), reason (1).*
- **Stretch:** Practice Q11: LEGB, `global` and `nonlocal` with an example and output.

**Use.** Notes 2.13, Figure 2.15, keyword table (closures may be left as reading) · Exam: Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.14 Create a module

*30 min · Session 9 · Easy*

::: keyidea
A module is a `.py` file you can import. Code under `if __name__ == "__main__":` runs only when the file is run directly.
:::

**Open with.** "Your billing functions are in three programs. VAT changes. How many places do you fix?" One file, shared, is the answer.

**Board example.** Make `canteen.py` and `sale.py` in **one folder**. Run `canteen.py`: `Testing canteen.py`, `True`. Run `sale.py`: `Subtotal: 250`, `With VAT: 282.5`; the test does not run. Draw Figure 2.16. Then the import forms: `import canteen`, `import canteen as c` (`c.with_vat(100)` → `113.0`), `from canteen import menu`; avoid `import *`. **Before class:** try the IDLE F5 steps once on a Windows lab PC; they were not tested on Windows. If they fail, use Command Prompt: `cd` to the folder, then `python`.

**Ask the class.**

1. "When does the code under `if __name__ == "__main__":` run?" → **only when the file itself is run, not when imported**. "Always" means `__name__` is unclear: show `c.__name__` → `'canteen'`.
2. "After `from canteen import menu`, does `canteen.VAT` work?" → **No; the name `canteen` was never imported**.
3. "`ModuleNotFoundError: No module named 'canteen'`, but the file exists?" → **different folders, or saved as `canteen.py.txt`**.

::: misconception
"I can name my file anything." A file called `random.py` hides the real module, because your folder is searched first. Remind them of the same warning from Unit 1.
:::

**Check before moving on.** "Write the import that lets you call `with_vat(100)` with no prefix." (`from canteen import with_vat`)

**Assign.**

- **Easy:** Practice Q7.
- **Core:** `shapes.py` with `square(side)` and `circle(r)` (`math.pi`) and a `__name__` test; `paint.py` imports only `circle` and prints r = 7 to 2 decimals. *Rubric: module with test block (2), import of one name (2), output (1).*
- **Stretch:** Practice Q12 (temperature module, three imports). Pairs list the errors in Q15; write the repair at home.

**Use.** Notes 2.14, Figure 2.16, forms of import table · Exam: Q7, Q12, Q15.
