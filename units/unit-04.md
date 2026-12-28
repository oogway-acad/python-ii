# Unit 4: Data Structures, Functions and Collections

## Learning objectives
By the end of this unit you will be able to:

1. Write list, nested list and dictionary comprehensions to filter, change, flatten and build data. *(Apply)*
2. Explain why a mutable default argument is shared between calls, and correct such a function. *(Understand, Analyse)*
3. Sort records by one or more keys with `key=`, `reverse=`, `itemgetter()`, `attrgetter()` and stable sorting. *(Apply)*
4. Use `namedtuple`, `deque`, `ChainMap`, `Counter`, `OrderedDict` and `defaultdict` in short programs. *(Apply)*
5. Explain why a subclass of `dict`, `list` or `str` can surprise you, and write safer classes with `UserDict`, `UserList` and `UserString`. *(Understand, Create)*
6. Choose the best container for a task and justify the choice. *(Evaluate)*

## Before you start
You should already know:

- Simple list comprehensions, the `lambda` function and a first look at the mutable default trap (Python I, Unit 5).
- Tuples, sorting with `key=`, and dictionary methods such as `get()` and `setdefault()` (Python I, Unit 6).
- Classes, inheritance, `super()`, `*args` and `**kwargs` (Unit 2); `raise` and `try`/`except` (Unit 3).

::: check
1. Write a list comprehension that gives the squares of 1 to 5.
2. `d = {"tea": 35}`. What do `d["momo"]` and `d.get("momo", 0)` each do?
3. In Unit 2, what does `super().__init__()` do inside a subclass?
:::

## The big picture
The college canteen keeps 300 orders a day. The owner asks: Which item sells most? Who are the top five customers? What were the last three orders? With loops and `if` tests, each answer needs about ten lines.

This unit gives you shorter tools. Comprehensions build lists and dictionaries in one line, and key functions sort records in any order. The standard module **`collections`** has ready-made containers (objects that hold other objects), each solving one common problem.

```mermaid
%% caption: Figure 4.1 — Concept map of Unit 4
mindmap
  root((Unit 4))
    Comprehensions
      List
      Nested list
      Dictionary
    Functions
      Default parameters
      Variable arguments
      Specialized sorts
    collections
      namedtuple and deque
      Counter and defaultdict
      ChainMap and OrderedDict
      UserDict, UserList, UserString
```

## 4.1 List Comprehensions
Marks arrive from a form as text, and some boxes are empty: `["78", "", "91", "abs", "64"]`. Can one line clean it?

::: definition
A **list comprehension** builds a new list from an iterable in one expression: `[expression for item in iterable if condition]`. The `if` part, called a **filter**, is optional; items that fail it are left out.
:::

You met this in Python I, Unit 5. Python runs `for` first, then `if`, then the expression at the front.

```mermaid
%% caption: Figure 4.2 — What happens to each item in a list comprehension
flowchart LR
  A{Another item?} -->|No| E[List is ready]
  A -->|Yes| B{Filter true?}
  B -->|No| A
  B -->|Yes| C[Evaluate expression]
  C --> D[Add to list]
  D --> A
```

::: {.example title="Cleaning marks from a form"}
```python
# clean_marks.py - filter, convert and label in comprehensions
raw = ["78", "", "91", "abs", "34"]
marks = [int(m) for m in raw if m.isdigit()]
results = ["Pass" if m >= 40 else "Fail" for m in marks]
print(marks)
print(results)
```

```text
[78, 91, 34]
['Pass', 'Pass', 'Fail']
```

1. **Filter at the end:** `if m.isdigit()` removes `""` and `"abs"`, so `int()` works on the rest. It would also drop `"78.5"`, because a dot is not a digit.
2. **Choice at the front:** `"Pass" if m >= 40 else "Fail"` is a conditional expression (Python I, Unit 4). It keeps every item and chooses its value.
:::

| Position of `if` | Job | Length of result | `else`? |
|---|---|---|---|
| After `for` | keep or drop an item | may be shorter | not allowed |
| Before `for` | choose between two values | same as input | required |

Use a normal loop when the work needs several steps, `try`/`except`, or only printing.

::: try
`prices = [150, 35, 180, 60]`. Make a list of the prices above Rs 50 with 13% VAT added, rounded to 2 places. Step 1: the filter is `if p > 50`. Write the whole comprehension.
:::

::: misconception
"`[m if m >= 40 for m in marks]` keeps only the passes." It reads like English, but it is a SyntaxError: an `if` at the front needs an `else`. To drop items, put the `if` after the `for`.
:::

::: keyidea
A filter after `for` decides **which** items enter the list; an `if`/`else` before `for` decides **what** each item becomes.
:::

::: check
1. What is `[n * 10 for n in range(6) if n % 2 == 1]`?
2. Why does `"abs"` not stop `clean_marks.py`?
:::

## 4.2 Nested List Comprehensions
A hall has rows of seats, and a class has rows of marks. How do you build such a table in one line, and how do you turn it back into one plain list?

::: definition
A **nested list** is a list whose items are lists. A **matrix** is a nested list used as a table: each inner list is one row, and all rows have the same length.

A **nested list comprehension** is a comprehension whose front expression is another comprehension. It builds a list of lists.

**Flattening** means turning a nested list into one plain list.
:::

Two forms look alike but do opposite jobs. Look at the brackets.

```python
# matrix_flat.py - building a matrix and flattening it
table = [[row * col for col in range(1, 5)] for row in range(1, 4)]
print(table)
flat = [n for row in table for n in row]
print(flat)
```

```text
[[1, 2, 3, 4], [2, 4, 6, 8], [3, 6, 9, 12]]
[1, 2, 3, 4, 2, 4, 6, 8, 3, 6, 9, 12]
```

| | Building a matrix | Flattening |
|---|---|---|
| Pattern | `[[... for col in ...] for row in ...]` | `[n for row in table for n in row]` |
| Inner brackets | yes: one new list per row | no: only one list is made |
| Outer loop | written **last** | written **first** |

When flattening, the two `for` parts run **left to right**, like nested loops:

```python
# flat_loop.py - flattening with a loop
table = [[1, 2], [3, 4]]
flat = []
for row in table:         # first for in the comprehension
    for n in row:         # second for
        flat.append(n)    # the front expression
print(flat)
```

```text
[1, 2, 3, 4]
```

```mermaid
%% caption: Figure 4.3 — Inner brackets make rows; without them you get one list
flowchart LR
  A["range of rows"] -->|"[[...] for row ...]"| M["Matrix: list of rows"]
  M -->|"[n for row in table for n in row]"| F["One plain list"]
```

Python 3.15 adds a shorter way to flatten, `[*row for row in table]`. In older versions it is a SyntaxError, so use the two-`for` form in the lab.

::: {.interactive file="comprehension-loop.html"}
With `table = [[1, 2], [3, 4]]`, predict the results of `[n * 10 for row in table for n in row]` and `[[n * 10 for n in row] for row in table]`. Then type each one on the page and watch which loop line belongs to which part of the comprehension.
:::

::: {.example title="Turning rows into columns"}
Each row holds one student's marks in three subjects. The teacher wants one list per subject. Swapping rows and columns is called **transposing** a matrix.

```python
# transpose.py - one list per subject
marks = [[78, 64, 85],      # Sita
         [91, 58, 70]]      # Hari
subjects = [[row[c] for row in marks] for c in range(3)]
print(subjects)
print([sum(s) / len(s) for s in subjects])
```

```text
[[78, 91], [64, 58], [85, 70]]
[84.5, 61.0, 77.5]
```

1. The **outer** loop `for c in range(3)` (written last) makes one new row per subject.
2. The **inner** comprehension takes item `c` from every student's row.
3. The last line averages each new row: (78 + 91) / 2 = 84.5.
:::

::: try
`week = [[4, 0, 6], [5, 5, 0]]` holds momo plates sold per day in two weeks. (a) Flatten it, leaving out the zeros. (b) Build a matrix with every number doubled. Step 1 for (a): start with `[n for w in week ...`.
:::

::: misconception
"`[[0] * 3] * 2` makes a 2 × 3 matrix of zeros." It prints correctly, but `* 2` repeats a reference to the **same** inner list. Changing one row changes both:

```python
>>> grid = [[0] * 3] * 2
>>> grid[0][0] = 9
>>> grid
[[9, 0, 0], [9, 0, 0]]
>>> grid = [[0] * 3 for _ in range(2)]
>>> grid[0][0] = 9
>>> grid
[[9, 0, 0], [0, 0, 0]]
```

The comprehension runs `[0] * 3` again for each row. (`_` names a loop variable you do not use.)
:::

::: keyidea
Brackets inside brackets build a list of lists; two `for` parts in one pair of brackets flatten, with the outer loop first.
:::

::: check
1. What are `[[x, x + 1] for x in (1, 5)]` and `[y for x in (1, 5) for y in (x, x + 1)]`?
2. Why does `[n for n in row for row in table]` give a NameError when `row` has not been created before?
:::

## 4.3 Dictionary Comprehensions
You have a list of items and a list of prices, and want a menu you can search by name. At Dashain, every price drops by 10%. Do you need a loop each time?

::: definition
A **dictionary comprehension** builds a new dictionary in one expression: `{key: value for item in iterable if condition}`. With no colon, `{expression for item in iterable}` is a **set comprehension**, which builds a set.
:::

```python
# menu_sale.py - build, change, filter and invert a dictionary
names = ["momo", "thukpa", "tea"]
prices = [180, 200, 35]
menu = {name: price for name, price in zip(names, prices)}
sale = {item: round(p * 0.9) for item, p in menu.items()}
cheap = {item: p for item, p in sale.items() if p < 170}
by_price = {p: item for item, p in menu.items()}
print(menu)
print(sale)
print(cheap)
print(by_price[200])
print(sorted({len(name) for name in names}))
```

```text
{'momo': 180, 'thukpa': 200, 'tea': 35}
{'momo': 162, 'thukpa': 180, 'tea': 32}
{'momo': 162, 'tea': 32}
thukpa
[3, 4, 6]
```

`by_price` **inverts** the dictionary: values become keys. The last line uses a set comprehension.

::: try
`marks = {"Sita": 78, "Hari": 35, "Gita": 91}`. Build a dictionary of only the students who passed (40 or more), with 2 bonus marks added. Step 1: loop over `marks.items()`.
:::

::: misconception
"Inverting a dictionary never loses data." Keys are unique, so if two items cost the same, the **last** one wins and the other disappears: `{p: i for i, p in {"tea": 35, "coffee": 35}.items()}` is `{35: 'coffee'}`. Invert only when the values are unique. Topic 4.12 shows how to group them instead.
:::

::: keyidea
`{key: value for ...}` builds a dictionary; a repeated key keeps only its last value.
:::

::: check
1. Write a dictionary comprehension that maps each number from 1 to 4 to its cube.
2. How does Python know that `{n for n in nums}` is a set and not a dictionary?
:::

## 4.4 Default Parameters
A library program lends a book to Sita. Then it lends one to Hari, and Hari's card shows Sita's book too. Nobody wrote code to share them. What happened?

::: definition
A **default parameter** has a value in the function definition, such as `rate=10`; it is used when the call gives no argument (Python I, Unit 5). The value is a **default argument**.

A **mutable default argument** is a default that can be changed, such as `[]`, `{}` or `set()`.
:::

### When is the default created?
Python evaluates a default **once**, when it runs the `def` line. It does not create it again for each call. You can see the stored values in the function's `__defaults__` attribute:

```python
# lend_trap.py - one list is shared by every call
def lend(book, card=[]):
    card.append(book)
    return card

print(lend.__defaults__)
sita = lend("Python")
hari = lend("Physics")
print(hari)
print(sita is hari, lend.__defaults__)
```

```text
([],)
['Python', 'Physics']
True (['Python', 'Physics'],)
```

```mermaid
%% caption: Figure 4.4 — Both calls use the one list made by the def line
flowchart LR
  D["def line runs once"] --> L["default list"]
  A["lend('Python')"] -->|appends to| L
  B["lend('Physics')"] -->|appends to| L
  L --> S["sita and hari"]
```

`sita` and `hari` are two names for one list. An immutable default such as `10` is safe, because nobody can change it.

### The cure: None
Use `None` to mean "no argument was given", and create the list **inside** the function, where the code runs on every call.

::: {.example title="The same trap inside a class"}
```python
# student_card.py - each object gets its own list
class Student:
    def __init__(self, name, books=None):
        self.name = name
        if books is None:
            books = []            # runs on every call: a new list
        self.books = books

sita = Student("Sita")
hari = Student("Hari")
sita.books.append("Python")
print(sita.books, hari.books)
```

```text
['Python'] []
```

1. With `books=[]`, both objects would hold the same list, and Hari would get Sita's book.
2. **Test with `is None`**, not `books = books or []`. An empty list counts as false, so `or` would throw away an empty list the caller passed and wanted filled.
:::

The same rule explains another surprise: `def log(msg, t=time.time()):` records the time of the `def` line, not of the call.

::: try
`def count_vote(name, votes={}):` adds 1 to `votes[name]` and returns `votes`. Step 1: say what a second, separate election would show. Then correct the function.
:::

::: misconception
"The default is a fresh empty list each time." The `[]` is on the `def` line, which runs only once. Code in the **body** runs on every call.
:::

::: keyidea
Defaults are created once, at `def` time. For a list, dict or set, use `None` and create the object in the body.
:::

::: check
1. In `lend_trap.py`, what would `lend("Maths", [])` return after the two calls? Why?
2. Why is `def fee(amount, rate=0.13)` safe?
3. A caller runs `my_card = []` and then `lend("Python", my_card)`. With `card = card or []` in the body, what is `my_card` afterwards?
:::

## 4.5 Variable Arguments
Unit 2 taught `*args` and `**kwargs`. What can they do together with this unit's comprehensions?

::: definition
**Variable arguments** let one function accept any number of arguments: `*args` collects extra positional arguments in a tuple, and `**kwargs` collects extra keyword arguments in a dictionary (Unit 2).
:::

A new use: merge **any number** of price lists. `*menus` collects the dictionaries, a comprehension with two `for` parts joins them, and `**changes` holds today's special prices.

```python
# merge_menus.py - any number of dicts, plus changes by name
def merge(*menus, **changes):
    result = {item: p for menu in menus for item, p in menu.items()}
    result.update(changes)
    return result

food = {"momo": 180, "thukpa": 200}
drinks = {"tea": 35, "lassi": 90}
print(merge(food, drinks, tea=40))
print(merge())
```

```text
{'momo': 180, 'thukpa': 200, 'tea': 40, 'lassi': 90}
{}
```

`menus` is the tuple `(food, drinks)`. Later values win, as in topic 4.3, and `food` and `drinks` do not change.

::: try
Write `count_all(*lists)`, which returns one dictionary with how many times each item appears in all the lists. Step 1: flatten with `[x for items in lists for x in items]`.
:::

::: misconception
"To merge a list of menus, call `merge(all_menus)`." Then `menus` holds one **list**, and `.items()` fails. Unpack it: `merge(*all_menus)` (as in Unit 2, topic 2.12).
:::

::: keyidea
In a definition `*` and `**` **collect** arguments; in a call they **unpack** them.
:::

::: check
1. Inside `merge(food, tea=40)`, what are `menus` and `changes`?
2. `*menus` has no value when you call `merge()`. Why is this not an error?
:::

## 4.6 Specialized Sorts
A merit list must show the highest marks first, and students with equal marks in alphabetical order. How do you sort by two things at once?

::: definition
A **key function** is given to `sorted()` or `list.sort()` as `key=`. Python calls it once for each item and compares the results, not the items (Python I, Unit 6).

A sort is **stable** if items with equal keys keep their original order. All Python sorts are stable.

**`itemgetter(i)`** and **`attrgetter("name")`**, from the standard module `operator`, create key functions: the first gets item `i` (an index or a dictionary key), the second gets an attribute.
:::

`sorted(x)` returns a new list and works on any iterable; `x.sort()` changes a list in place and returns `None`. Both accept `key=` and `reverse=True` (largest first).

### Choosing a key

```python
>>> from operator import itemgetter
>>> sorted(["sita", "Uma", "gita"])
['Uma', 'gita', 'sita']
>>> sorted(["sita", "Uma", "gita"], key=str.lower)
['gita', 'sita', 'Uma']
>>> rows = [("Sita", "BCA", 78), ("Om", "BIT", 91), ("Gita", "BCA", 91)]
>>> sorted(rows, key=itemgetter(2), reverse=True)
[('Om', 'BIT', 91), ('Gita', 'BCA', 91), ('Sita', 'BCA', 78)]
>>> itemgetter(1, 0)(rows[0])
('BCA', 'Sita')
```

Capital letters come before small letters, so use `key=str.lower` for names. Om and Gita tie on marks and keep their original order: `reverse=True` does **not** reverse ties. `itemgetter(1, 0)` returns a tuple, so it sorts by course, then by name.

| Key | Use it for |
|---|---|
| `key=itemgetter(2)` or `itemgetter("marks")` | tuples and lists, or dictionaries |
| `key=attrgetter("marks")` | objects of a class |
| `key=len`, `key=str.lower` | an existing function |
| `key=lambda r: r[1] * r[2]` | a value you must calculate |

### Several keys, different directions
- **One pass, tuple key:** `key=lambda s: (-s.marks, s.name)` (Python I, Unit 6). The minus sign reverses a **number**. It does not work on a string.
- **Two passes, stable sort.** This is new: sort by the **least** important key first, then by the **most** important key. Stability keeps the first order inside each group of ties.

```mermaid
%% caption: Figure 4.5 — Two-pass sort: least important key first
flowchart LR
  A["Records"] --> B["Pass 1: sort by name"]
  B --> C["Pass 2: sort by marks, reverse=True"]
  C --> D["Highest marks first, ties A to Z"]
```

::: {.example title="A merit list in two ways"}
```python
# merit_list.py - marks high to low, ties by name A to Z
from operator import attrgetter

class Student:
    def __init__(self, name, course, marks):
        self.name, self.course, self.marks = name, course, marks

students = [Student("Sita", "BCA", 78), Student("Om", "BIT", 91),
            Student("Gita", "BCA", 91), Student("Bal", "BIT", 78)]

one_pass = sorted(students, key=lambda s: (-s.marks, s.name))

two_pass = sorted(students, key=attrgetter("name"))          # least important
two_pass.sort(key=attrgetter("marks"), reverse=True)         # most important
print([s.name for s in one_pass])
print(one_pass == two_pass)

# course Z to A, then name A to Z: strings, so two passes
students.sort(key=attrgetter("name"))
students.sort(key=attrgetter("course"), reverse=True)
print([(s.course, s.name) for s in students])
```

```text
['Gita', 'Om', 'Bal', 'Sita']
True
[('BIT', 'Bal'), ('BIT', 'Om'), ('BCA', 'Gita'), ('BCA', 'Sita')]
```

1. **One pass:** -91 is smaller than -78, so 91 comes first; equal marks are then compared by name.
2. **Two passes:** pass 1 gives Bal, Gita, Om, Sita. Pass 2 moves 91 up; Gita stays before Om, and Bal before Sita.
3. **Course Z to A:** you cannot write `-s.course`, so use two passes.
:::

::: try
`sales = [("momo", 40), ("tea", 90), ("lassi", 40)]`. Sort by plates sold, highest first, with ties in **Z to A** order. Step 1: the least important key is the name, so sort by it first. Write both lines with `itemgetter()`.
:::

::: misconception
"Sort by the most important key first." It feels natural, but the **last** sort decides the main order; earlier sorts survive only inside its ties. So the most important key goes last.
:::

::: keyidea
`key=` says what to compare. For several keys use a tuple, or sort several times from the least to the most important key.
:::

::: check
1. A student writes `top = marks.sort(reverse=True)` and prints `top`. What appears, and why?
2. Write a key that sorts words by length, longest first, then alphabetically.
3. Why do two passes work only because the sort is stable?
:::

## 4.7 namedtuple()
In `row[2] * row[1]`, which is the price and which is the quantity? A plain tuple makes the reader remember positions.

::: definition
**`namedtuple()`** is a function in the `collections` module that creates a new tuple class whose items also have names, called **fields**. An object of that class is still a tuple.
:::

```python
# order_line.py - a tuple whose items have names
from collections import namedtuple

Order = namedtuple("Order", ["item", "qty", "price"], defaults=[0])
line = Order("momo", 3, 180)
print(line)
print(line.qty * line.price, line[1], line == ("momo", 3, 180))
changed = line._replace(qty=4)
print(changed.qty, line.qty)
print(Order("tea", 2))
print(line._asdict())
```

```text
Order(item='momo', qty=3, price=180)
540 3 True
4 3
Order(item='tea', qty=2, price=0)
{'item': 'momo', 'qty': 3, 'price': 180}
```

- The first argument is the class name; the second lists the fields. `defaults` fills fields from the **right**, so here only `price` has a default.
- `_replace()` returns a changed copy, and `_asdict()` returns a dictionary.

**Compared with a plain tuple**, it is readable, and indexing and unpacking still work. **Compared with a dictionary**, it is immutable, every record has the same fields, and you write `line.qty` instead of `line["qty"]`. In a dictionary, assigning to a mistyped key silently adds a new key. If the data must change, or needs methods, write a class (Unit 2).

::: try
Create a namedtuple `Student` with fields `name` and `marks`, make a list of three students, and print the name of the topper. Step 1: use `max()` with `key=attrgetter("marks")`.
:::

::: misconception
"`line._replace(qty=4)` changes `line`." A namedtuple is immutable, so you must store the new object. Direct assignment fails too: `line.qty = 4` gives `AttributeError: can't set attribute`.
:::

::: keyidea
A namedtuple is an immutable record: a tuple you can read by name.
:::

::: check
1. `Point = namedtuple("Point", "x y")` and `Size = namedtuple("Size", "w h")`. Why is `Point(2, 3) == Size(2, 3)` True, and why can this be a trap?
2. When would you choose a class instead of a namedtuple?
:::

## 4.8 deque
Customers at a bank take tokens. The first to arrive is served first. With a list, `tokens.pop(0)` works, but every other item must move one place to the left. With 100,000 items, that is slow.

::: definition
A **queue** is a line of items where the first one in is the first one out. A **stack** is the opposite: the last one in is the first one out.

A **`deque`** (said "deck", short for double-ended queue) is a container from `collections` that adds and removes items quickly at **both** ends.
:::

```mermaid
%% caption: Figure 4.6 — A deque is fast at both ends
flowchart LR
  A["appendleft()"] --> L[Left end]
  L --> B["popleft()"]
  L --- M[Items] --- R[Right end]
  C["append()"] --> R
  R --> D["pop()"]
```

::: {.example title="A token queue and the last three orders"}
```python
# token_queue.py - a queue, and a history of fixed length
from collections import deque

tokens = deque(["Sita", "Hari"])
tokens.append("Gita")             # joins at the back
tokens.appendleft("Grandma")      # priority: at the front
while tokens:
    print("Serving", tokens.popleft())

recent = deque(maxlen=3)
for order in ["momo", "tea", "lassi", "thukpa"]:
    recent.append(order)
print(recent)
```

```text
Serving Grandma
Serving Sita
Serving Hari
Serving Gita
deque(['tea', 'lassi', 'thukpa'], maxlen=3)
```

With `maxlen=3`, adding a fourth item drops the oldest one from the other end.
:::

`popleft()` on an empty deque raises `IndexError: pop from an empty deque`, so test `while tokens:` first.

::: try
Start with `d = deque([1, 2, 3], maxlen=3)`. Step 1: after `d.append(4)`, `d` holds 2, 3, 4. What does it hold after `d.appendleft(9)`?
:::

::: misconception
"A deque is a faster list, so always use it." It is fast only at the ends. Reading the middle of a long deque, such as `d[50000]`, is slow, and slicing fails: `d[0:2]` raises a TypeError. Use a list for access by position.
:::

::: keyidea
Use a deque when items enter or leave at the ends; add `maxlen` to keep only the newest ones.
:::

::: check
1. Which two methods turn a deque into a stack?
2. A program must keep the last 100 lines of a huge log file. Why does `deque(file, maxlen=100)` use little memory?
:::

## 4.9 ChainMap
An app has default settings, and each user may change a few. You want "the user's value if there is one, otherwise the default", without copying everything.

::: definition
A **`ChainMap`** groups several dictionaries (called **maps**) into one view. A lookup searches them in order and returns the first match.
:::

```mermaid
%% caption: Figure 4.7 — A ChainMap lookup takes the first match
flowchart LR
  Q["settings[key]"] --> A{In user?}
  A -->|Yes| U[User value]
  A -->|No| B{In defaults?}
  B -->|Yes| D[Default value]
  B -->|No| E[KeyError]
```

```python
# app_settings.py - user settings on top of defaults
from collections import ChainMap

defaults = {"language": "English", "font": 12, "theme": "light"}
user = {"language": "Nepali"}
settings = ChainMap(user, defaults)
print(settings["language"], settings["font"])
defaults["font"] = 14              # a live view, not a copy
print(settings["font"])
settings["theme"] = "dark"         # writes to the FIRST map only
print(user)
print(defaults["theme"])
```

```text
Nepali 12
14
{'language': 'Nepali', 'theme': 'dark'}
light
```

With plain dictionaries, `defaults | user` (Python 3.9+) makes a merged **copy**: later changes in `defaults` do not appear in it. Note the order: in a merge the **last** dictionary wins; in a ChainMap the **first** wins.

::: try
Using the program above, step 1: `del settings["theme"]` removes `"theme"` from `user`. What does `settings["theme"]` return now, and why?
:::

::: misconception
"Deleting through the ChainMap deletes the key everywhere." Writing and deleting use only the first map. `del settings["font"]` raises a KeyError, although `settings["font"]` can be read, because `font` is only in `defaults`.
:::

::: keyidea
A ChainMap reads from all its maps, first match wins, but writes and deletes only in the first.
:::

::: check
1. Why does the app put `user` before `defaults`?
2. When would you prefer `defaults | user` to a ChainMap?
:::

## 4.10 Counter
Which item sold most today? With a plain dictionary you write `count[x] = count.get(x, 0) + 1` in a loop, then sort. Python has a class for this job.

::: definition
A **`Counter`** is a subclass of `dict` that counts hashable items (values that can be dictionary keys): each key is an item and its value is the count.
:::

```python
# best_seller.py - count orders and compare stock
from collections import Counter

orders = ["momo", "tea", "momo", "lassi", "tea", "momo"]
sold = Counter(orders)
print(sold)
print(sold.most_common(2))
print(sold["pizza"], "pizza" in sold)
sold.update(["tea", "tea"])        # adds to the counts
print(sold["tea"], sum(sold.values()))
stock = Counter(momo=10, tea=4, lassi=5)
print(stock - sold)
```

```text
Counter({'momo': 3, 'tea': 2, 'lassi': 1})
[('momo', 3), ('tea', 2)]
0 False
4 8
Counter({'momo': 7, 'lassi': 4})
```

- `most_common(n)` returns the `n` highest counts as (item, count) tuples. Ties keep the order in which they were first met.
- A missing item gives 0, not a KeyError, and is not added.
- `update()` **adds** counts; in a plain dictionary it replaces values.
- `stock - sold` keeps only counts above zero: tea (4 - 4 = 0) is gone. `+` follows the same rule.

::: try
Count the letters of `"pokhara"` and print the most common one. Step 1: a string is an iterable of characters, so `Counter("pokhara")` counts letters.
:::

::: misconception
"`Counter("momo tea momo")` counts words." A string gives **characters**, so it counts letters and spaces. Split it first: `Counter("momo tea momo".split())`.
:::

::: keyidea
Give `Counter` an iterable and it counts the items; `most_common()` ranks them.
:::

::: check
1. What is `Counter([1, 1, 2])[3]`, and how does a plain dictionary differ?
2. Stock has 2 teas and 5 are ordered. Why is `stock - orders` a poor way to find the shortage? Which subtraction shows it?
:::

## 4.11 OrderedDict
Older books say "use OrderedDict, because a dictionary has no order". Is that still true?

::: definition
An **`OrderedDict`** is a subclass of `dict` with extra tools for working with the order of its keys.
:::

**No, it is no longer true.** Since Python 3.7 every `dict` keeps insertion order (Python I, Unit 6). Three differences remain:

| | `dict` | `OrderedDict` |
|---|---|---|
| Keeps insertion order | yes (3.7+) | yes |
| `==` between two of them | ignores order | **order matters** |
| Move a key to either end | no method | `move_to_end(key, last=True)` |
| `popitem()` | last item only | last, or first with `popitem(last=False)` |

```python
>>> from collections import OrderedDict
>>> dict(a=1, b=2) == dict(b=2, a=1)
True
>>> OrderedDict(a=1, b=2) == OrderedDict(b=2, a=1)
False
>>> OrderedDict(a=1, b=2) == dict(b=2, a=1)
True
```

A trap: compared with a plain `dict`, order is ignored again.

::: {.example title="Recently viewed products (at most three)"}
A shopping app shows the last three **different** products you viewed, newest last. (A deque would keep repeats.)

```python
# recent_items.py - a small "recently viewed" list
from collections import OrderedDict

recent = OrderedDict()
for item in ["phone", "bag", "shoes", "phone", "watch"]:
    recent[item] = True
    recent.move_to_end(item)           # newest goes to the end
    if len(recent) > 3:
        recent.popitem(last=False)     # remove the oldest
    print(list(recent))
```

```text
['phone']
['phone', 'bag']
['phone', 'bag', 'shoes']
['bag', 'shoes', 'phone']
['shoes', 'phone', 'watch']
```

1. Assigning to an existing key does **not** move it, so `move_to_end()` is needed when `phone` is viewed again.
2. When `watch` makes four, the oldest, `bag`, is removed.
:::

::: try
`d = OrderedDict(a=1, b=2, c=3)`. Step 1: `d.move_to_end("c", last=False)` puts `c` first. What does `d.popitem()` return now?
:::

::: misconception
"OrderedDict keeps its keys **sorted**." It keeps **insertion** order, not alphabetical order. For sorted keys, loop over `sorted(d)`.
:::

::: keyidea
A plain `dict` already keeps order; use OrderedDict only to reorder keys, remove the oldest, or compare with order.
:::

::: check
1. Give one task where a `dict` is enough and one where OrderedDict is better.
2. What happens to `recent` without the `move_to_end()` line when `watch` is added?
:::

## 4.12 defaultdict
You want to group students by course. In a plain dictionary, the first student of each course gives a KeyError unless you use `setdefault()`.

::: definition
A **`defaultdict`** is a subclass of `dict` that creates a value when you use `d[key]` with a missing key. It gets the value by calling its **default factory**: a function that needs no arguments, such as `list`, `int` or `set`.
:::

```python
# group_course.py - group names, and add up fees, by course
from collections import defaultdict

rows = [("Sita", "BCA", 500), ("Hari", "BIT", 700), ("Gita", "BCA", 300)]
groups = defaultdict(list)
paid = defaultdict(int)
for name, course, fee in rows:
    groups[course].append(name)      # missing course: starts with []
    paid[course] += fee              # missing course: starts with 0
print(dict(groups))
print(dict(paid))
print(groups["BBA"], "BBA" in groups)
```

```text
{'BCA': ['Sita', 'Gita'], 'BIT': ['Hari']}
{'BCA': 800, 'BIT': 700}
[] True
```

`list()` returns `[]` and `int()` returns 0. The factory runs again for every missing key, so each course gets its **own** list.

```mermaid
%% caption: Figure 4.8 — What d[key] does in a defaultdict
flowchart LR
  A["d[key]"] --> B{Key exists?}
  B -->|Yes| C[Return its value]
  B -->|No| D["Call factory, e.g. list()"]
  D --> E[Store it under key]
  E --> C
```

The last output line is the trap: only **reading** `groups["BBA"]` added an empty course. To look without adding, use `in` or `get()`.

::: try
Group the words `["momo", "tea", "milk", "toast"]` by first letter. Step 1: `by_letter = defaultdict(list)`. Write the loop.
:::

::: misconception
"`defaultdict(0)` starts each key at 0." The argument must be a **function**, not a value, so this is a `TypeError: first argument must be callable or None`. Write `defaultdict(int)`, or `defaultdict(lambda: 100)` for another start value.
:::

::: keyidea
`defaultdict(list)` groups and `defaultdict(int)` totals, but every `d[key]` on a missing key **adds** that key.
:::

::: check
1. Why do you write `defaultdict(list)` and not `defaultdict(list())`?
2. A report shows courses with no students. The code has `if groups[c]:`. Explain the bug and correct it.
:::

## 4.13 UserDict
A shop wants a price dictionary that refuses negative prices. Is it enough to subclass `dict` and change how items are stored?

::: definition
**`UserDict`** is a class in `collections` made to be subclassed. It behaves like a dictionary but keeps its items in an ordinary dictionary, the attribute **`data`**.
:::

`d[key] = value` runs the special method `__setitem__` (like `__init__`, Python calls it for you). The program below overrides it in two classes.

::: {.example title="Why subclassing dict directly can surprise you"}
```python
# price_check.py - the same rule in a dict and in a UserDict
from collections import UserDict

class PriceDict(dict):
    def __setitem__(self, item, price):
        if price < 0:
            raise ValueError(f"bad price for {item}")
        super().__setitem__(item, price)

class PriceUser(UserDict):
    def __setitem__(self, item, price):
        if price < 0:
            raise ValueError(f"bad price for {item}")
        super().__setitem__(item, price)

menu = PriceDict(tea=-35)          # no error!
menu.update(momo=-180)             # no error!
print(menu)

for attempt in ("create", "update"):
    try:
        if attempt == "create":
            PriceUser(tea=-35)
        else:
            PriceUser().update(momo=-180)
    except ValueError as e:
        print(attempt, "->", e)
```

```text
{'tea': -35, 'momo': -180}
create -> bad price for tea
update -> bad price for momo
```

1. In `PriceDict`, only `menu["tea"] = -35` would be checked. The built-in `__init__()`, `update()` and `setdefault()` store items directly, in fast C code, and **bypass** your `__setitem__`.
2. In `PriceUser`, the same methods are written in Python and use `self[key] = value`, so your rule always runs.
:::

```mermaid
%% caption: Figure 4.9 — update() skips your method in dict, not in UserDict
flowchart LR
  A["update() on dict subclass"] --> S["Built-in storage"]
  B["update() on UserDict subclass"] --> C["Your __setitem__"]
  C --> D["self.data"]
```

A direct `dict` subclass is fine when you only **add** methods and change none.

::: try
Write `LowerDict(UserDict)`, which stores every key in small letters. Step 1: `def __setitem__(self, key, value):`. Finish it and test it with `LowerDict(MOMO=180)`.
:::

::: misconception
"A UserDict **is** a dict." It only behaves like one: `isinstance(PriceUser(), dict)` is False, and a function that insists on a real `dict` may refuse it. Pass it `d.data` instead.
:::

::: keyidea
To change how a dictionary stores items, subclass UserDict: its other methods go through your `__setitem__`.
:::

::: check
1. In `PriceDict`, which of these are checked: `m["x"] = -1`, `m.update(x=-1)`, `m.setdefault("x", -1)`?
2. Inside `PriceUser.__setitem__`, why would `self[item] = price` be a mistake?
:::

## 4.14 UserList
You want a list of marks that can give its own average, even after you slice it. Does a subclass of `list` work?

::: definition
**`UserList`** is a class in `collections` that behaves like a list and is made to be subclassed. Its items are in an ordinary list, the attribute `data`.
:::

```python
# marks_list.py - slices keep the class in UserList only
from collections import UserList

class PlainMarks(list):
    pass

class Marks(UserList):
    def average(self):
        return sum(self.data) / len(self.data)

m = Marks([60, 70, 80, 90])
print(m.average(), m[2:].average())
print(type(PlainMarks([60, 70])[:1]).__name__, type(m[:1]).__name__)
```

```text
75.0 85.0
list Marks
```

A slice or `+` on a `list` subclass gives a plain `list`, without your methods. UserList gives back your own class.

::: try
Add a method `best()` to `Marks` that returns the highest mark, and call it on the first two marks of `m`. Step 1: the items are in `self.data`.
:::

::: misconception
"As in UserDict, one override controls every way of adding." Not here. UserList's `append()`, `insert()`, `extend()`, `+=` and `m[0] = x` each work directly on `self.data`. To check new items, override **each** of them, and `__init__()` too.
:::

::: keyidea
UserList keeps your class after slicing and `+`, but each adding method must be overridden separately.
:::

::: check
1. Why would `PlainMarks([60, 70, 80])[1:].average()` fail even if `PlainMarks` had an `average()` method?
2. You only need the average of one list, once. Should you write a UserList subclass?
:::

## 4.15 UserString
A name should know its own initials. You subclass `str`, call `.title()` on it, and your method is gone. Why?

::: definition
**`UserString`** is a class in `collections` that behaves like a string and is made to be subclassed. Its text is an ordinary `str`, the attribute `data`.
:::

String methods return **new** strings (Unit 1). On a `str` subclass the new string is a plain `str`; on a UserString subclass, methods that return one new string, such as `title()`, `upper()` and `replace()`, give an object of your class. (`split()` still gives plain strings.)

```python
# person_name.py - the class survives title()
from collections import UserString

class Name(UserString):
    def initials(self):
        return "".join(w[0] for w in self.data.split())

n = Name("sita kumari sharma").title()
print(n, n.initials(), type(n).__name__)
print(isinstance(n, str))
print(", ".join([str(n), "Hari"]))
```

```text
Sita Kumari Sharma SKS Name
False
Sita Kumari Sharma, Hari
```

(Inside `join()`, `w[0] for w in ...` is a generator expression, Unit 2, topic 2.9.)

::: try
Add a method `short()` to `Name` that returns the first name and the initial of the last, such as `Sita S.` Step 1: `words = self.data.split()`.
:::

::: misconception
"A UserString can be used everywhere a string can." It is not a `str`, so `", ".join([n, "Hari"])` is a TypeError. Convert it first with `str(n)`.
:::

::: keyidea
UserString methods that return a new string, such as `title()`, give your own class; convert with `str()` when real text is needed.
:::

### Which container when?

| You need to… | Use | Not |
|---|---|---|
| keep items in order, read by position | `list` | `deque` |
| keep each value only once | `set` | `list` |
| look up a value by key, in insertion order | `dict` | `OrderedDict` |
| store a small record that never changes | `namedtuple` | plain tuple with `row[2]` |
| add and remove at the ends; keep the last *n* | `deque` | `list.pop(0)` |
| count items and rank them | `Counter` | `get(x, 0) + 1` |
| group items or add totals by key | `defaultdict` | `if key not in d` |
| search several dictionaries in order | `ChainMap` | a merged copy |
| move keys, or remove the oldest key | `OrderedDict` | `dict` |
| change how a dict, list or string behaves | `UserDict`, `UserList`, `UserString` | subclass of `dict`, `list`, `str` |

::: check
1. Why does `person_name.py` print `Name` as the type after `title()`?
2. Choose a container for (a) an undo history of the last 20 actions and (b) the number of votes per candidate.
:::

## Connections
This unit used classes, inheritance and `*args` from Unit 2, and `raise` from Unit 3. In Unit 5 your programs get windows, and these containers hold the data behind them. In Unit 6 you can group, count and sort rows from a database.

## Summary
- In a comprehension, `if` after `for` filters; `if`/`else` before `for` chooses a value.
- `[[...] for row in ...]` builds a matrix; `[n for row in table for n in row]` flattens, outer loop first.
- A dictionary comprehension keeps only the last value of a repeated key.
- A default is created once: use `None` for a list, dict or set.
- `*args` and `**kwargs` collect any number of arguments.
- All Python sorts are stable; for several passes, sort by the most important key last.
- A namedtuple is an immutable record; a deque is fast at both ends, and `maxlen` keeps the newest items.
- Counter counts, defaultdict groups and totals, and ChainMap searches several dictionaries but writes only to the first.
- `dict` keeps insertion order; OrderedDict adds `move_to_end()`, `popitem(last=False)` and order-sensitive `==`.
- Built-in `dict` methods bypass an overridden `__setitem__`; UserDict methods use it.
- Slices of a UserList, and new strings from a UserString, keep your class.

## Key terms
| Term | Meaning |
|---|---|
| List comprehension | `[expression for item in iterable if condition]`, builds a list |
| Filter | the `if` after `for`, which leaves items out |
| Nested list / matrix | a list of lists / one used as a table with equal rows |
| Nested list comprehension | a comprehension whose front expression is a comprehension |
| Flattening | turning a nested list into one plain list |
| Dictionary / set comprehension | `{key: value for ...}` / `{expression for ...}` |
| Default parameter | a parameter with a value used when no argument is given |
| Default argument | the value of a default parameter |
| Mutable default argument | a changeable default, shared by all calls |
| Variable arguments | `*args` and `**kwargs`, any number of arguments |
| Key function | a function whose results are compared in a sort |
| Stable sort | a sort that keeps the original order of equal keys |
| `itemgetter`, `attrgetter` | make key functions from an index or key, or an attribute |
| `namedtuple()` | creates a tuple class with named fields |
| Field | a named item of a namedtuple |
| Queue / stack | first in, first out / last in, first out |
| `deque` | a container that is fast at both ends |
| `ChainMap` | one view over several dictionaries; first match wins |
| Map (ChainMap) | one of the dictionaries it searches |
| `Counter` | a dict subclass that counts items |
| `OrderedDict` | a dict subclass with tools for key order |
| `defaultdict` | a dict subclass that creates missing values |
| Default factory | the function a defaultdict calls for a missing key |
| `UserDict`, `UserList`, `UserString` | classes made to be subclassed; contents are in `data` |

## Practice questions

### Short answer
**Q1.** Differentiate between `if` after `for` and `if`/`else` before `for` in a list comprehension. *[2 marks · Understand]*

**Q2.** Write one list comprehension that flattens `[[1, 2], [3], [4, 5]]` and keeps only odd numbers. *[2 marks · Apply]*

**Q3.** What is printed by the two calls? Explain. *[2 marks · Analyse]*

```python
def tag(word, tags=[]):
    tags.append(word)
    return len(tags)
print(tag("a"), tag("b"))
```

**Q4.** State two things that OrderedDict can do and a plain `dict` cannot. *[2 marks · Remember]*

**Q5.** Compare what `d["x"]` does for a missing key in a `dict`, a Counter and a `defaultdict(int)`. *[2 marks · Understand]*

**Q6.** `c = ChainMap({"a": 1}, {"a": 5, "b": 2})`. After `c["b"] = 9`, write the two dictionaries. *[2 marks · Apply]*

### Medium answer
**Q7.** What is the mutable default argument problem? Explain with a program and its output, and write the corrected program. *[5 marks · Understand]*

**Q8.** Write a program that sorts `[("Sita", "Kaski"), ("Om", "Lalitpur"), ("Bal", "Kaski")]` by district from Z to A, and by name from A to Z inside each district. Explain the role of stability. *[5 marks · Apply]*

**Q9.** What is a namedtuple? Compare it with a plain tuple and with a class of your own (Unit 2). Give an example. *[5 marks · Understand]* *(links Unit 2)*

**Q10.** Write a UserDict subclass `Stock` that raises a ValueError for a quantity below 0, and show that it also works with `update()`. Why would a `dict` subclass fail? *[5 marks · Apply]* *(links Units 2 and 3)*

### Long answer
**Q11.** Explain list, nested list and dictionary comprehensions with syntax and examples. Include the difference between building a matrix and flattening, and say when a loop is better. *[10 marks · Understand]*

**Q12.** Describe any five classes of the `collections` module. For each, give the problem it solves, an example with output, and one mistake to avoid. *[10 marks · Understand]*

### Application
**Q13.** A canteen saves each order as a line of text: `name,item,amount`. One line is damaged. *[10 marks · Create]* *(links Unit 3)*

```text
Sita,momo,180
Hari,tea,35
Gita,momo
Hari,momo,180
Sita,tea,35
Gita,lassi,90
```

(a) Choose a container for each need and justify it: one order, sales per item, total spent per customer, the last two orders. (b) Write a program that skips damaged lines and prints the best seller, the customers from highest to lowest spending (ties A to Z) and the last two orders. (c) A friend writes `if spent["Ram"] > 0:` to check a customer. What goes wrong when `spent` is a defaultdict?

## Answers

### Before you start
1. `[n * n for n in range(1, 6)]`, which is `[1, 4, 9, 16, 25]`.
2. `d["momo"]` raises a KeyError, because the key is missing. `d.get("momo", 0)` returns 0 and does not change `d`.
3. It calls the `__init__()` method of the parent class, so the parent's part of the object is set up too.

### 4.1 List Comprehensions
1. `[10, 30, 50]`. The filter keeps 1, 3 and 5, and the expression multiplies each by 10.
2. `"abs".isdigit()` is False, so the filter drops it before `int()` is called. Without the filter, `int("abs")` would raise a ValueError.

**Your turn:** `[round(p * 1.13, 2) for p in prices if p > 50]` gives `[169.5, 203.4, 67.8]`. The price 35 is dropped by the filter.

### 4.2 Nested List Comprehensions
1. The first is `[[1, 2], [5, 6]]`: inner brackets make one list for each `x`. The second is `[1, 2, 5, 6]`: two `for` parts in one pair of brackets give one plain list.
2. The `for` parts run from left to right. `for n in row` comes first and needs `row`, but `row` is created only by the second `for`. Write the outer loop first: `[n for row in table for n in row]`.

**Your turn:** (a) `[n for w in week for n in w if n > 0]` gives `[4, 6, 5, 5]`. (b) `[[n * 2 for n in w] for w in week]` gives `[[8, 0, 12], [10, 10, 0]]`. Part (b) needs inner brackets because the result must have rows.

### 4.3 Dictionary Comprehensions
1. `{n: n ** 3 for n in range(1, 5)}`, which is `{1: 1, 2: 8, 3: 27, 4: 64}`.
2. There is no colon. `key: value` before `for` makes a dictionary; a single expression makes a set.

**Your turn:** `{name: m + 2 for name, m in marks.items() if m >= 40}` gives `{'Sita': 80, 'Gita': 93}`. Hari is dropped, because the filter tests the original 35.

### 4.4 Default Parameters
1. `['Maths']`. The call passes its own new list, so the shared default is not used.
2. A float is immutable. No call can change the stored 0.13, so sharing it does no harm.
3. Still `[]`. The empty list counts as false, so `card or []` makes a new list, and the book goes into that one. With `if card is None:`, `my_card` would become `['Python']`.

**Your turn:** The second election would start with the votes of the first one, because both use the one dictionary made at the `def` line. Corrected:

```python
# count_vote.py - a new dictionary for each election
def count_vote(name, votes=None):
    if votes is None:
        votes = {}
    votes[name] = votes.get(name, 0) + 1
    return votes

first = count_vote("Sita")
first = count_vote("Sita", first)
second = count_vote("Hari")
print(first, second)
```

```text
{'Sita': 2} {'Hari': 1}
```

### 4.5 Variable Arguments
1. `menus` is the tuple `(food,)` with one dictionary, and `changes` is `{'tea': 40}`.
2. `*menus` accepts zero or more arguments. With none, it is the empty tuple `()`, so the comprehension gives `{}`.

**Your turn:**

```python
# count_all.py - count items over any number of lists
def count_all(*lists):
    counts = {}
    for item in [x for items in lists for x in items]:
        counts[item] = counts.get(item, 0) + 1
    return counts

print(count_all(["momo", "tea"], ["tea"], ["tea", "lassi"]))
```

```text
{'momo': 1, 'tea': 3, 'lassi': 1}
```

### 4.6 Specialized Sorts
1. `None`. `list.sort()` changes the list in place and returns `None`. Use `top = sorted(marks, reverse=True)`.
2. `key=lambda w: (-len(w), w)`. The length is a number, so the minus sign puts the longest first; equal lengths are compared alphabetically.
3. The second pass sees many items with equal keys. Only a stable sort promises to keep those items in the order made by the first pass. Without this, the first pass would be wasted.

**Your turn:**

```python
# sales_sort.py - plates high to low, ties Z to A
from operator import itemgetter
sales = [("momo", 40), ("tea", 90), ("lassi", 40)]
sales.sort(key=itemgetter(0), reverse=True)     # least important
sales.sort(key=itemgetter(1), reverse=True)     # most important
print(sales)
```

```text
[('tea', 90), ('momo', 40), ('lassi', 40)]
```

Here both directions are reversed, so one call with `key=itemgetter(1, 0), reverse=True` gives the same result.

### 4.7 namedtuple()
1. Both are tuples, and tuples compare only their values, not their class or field names. It is a trap because a point and a size are different things, but Python will not warn you when you mix them.
2. When the data must change after it is created, or when the object needs its own methods.

**Your turn:**

```python
# topper.py - the student with the highest marks
from collections import namedtuple
from operator import attrgetter
Student = namedtuple("Student", ["name", "marks"])
group = [Student("Sita", 78), Student("Hari", 91), Student("Gita", 85)]
print(max(group, key=attrgetter("marks")).name)
```

```text
Hari
```

### 4.8 deque
1. `append()` and `pop()`: both work at the right end, so the last item in is the first out. (`appendleft()` and `popleft()` also work.)
2. The deque takes the lines one at a time and never holds more than 100; each new line drops the oldest one. Reading all lines into a list would keep the whole file in memory.

**Your turn:** 9, 2, 3. The deque is full, so adding at the left drops an item from the right end, the 4.

### 4.9 ChainMap
1. The first match wins, so a user's own value must be found before the default.
2. When you want a separate copy that does not change later, for example to keep or send the final settings.

**Your turn:** `'light'`. The key is no longer in `user`, so the search goes on to `defaults`, where `"theme"` is still `"light"`.

### 4.10 Counter
1. 0. A Counter gives 0 for a missing item; a plain dictionary raises a KeyError.
2. `stock - orders` gives 2 - 5 = -3 for tea, and the result keeps only counts above zero, so tea disappears. `orders - stock` gives `Counter({'tea': 3})`: 3 teas are missing.

**Your turn:** `Counter("pokhara").most_common(1)` gives `[('a', 2)]`.

### 4.11 OrderedDict
1. A `dict` is enough for a menu printed in the order it was typed. OrderedDict is better for a "recently viewed" list, which moves a key to the end and removes the oldest.
2. `phone` stays in first place when it is viewed again, so when `watch` is added, `phone` is removed as the "oldest", although it was viewed just before. The result is `['bag', 'shoes', 'watch']`.

**Your turn:** `('b', 2)`. The order is now c, a, b, and `popitem()` removes the last item.

### 4.12 defaultdict
1. The factory must be a function that can be called for each missing key. `list` is that function; `list()` calls it at once and passes an empty list, which is not callable, so it is a TypeError.
2. `groups[c]` reads a missing key, so the defaultdict adds it with an empty list, and the report later shows it. Use `if c in groups:` or `if groups.get(c):`.

**Your turn:**

```python
# by_letter.py - group words by first letter
from collections import defaultdict
by_letter = defaultdict(list)
for word in ["momo", "tea", "milk", "toast"]:
    by_letter[word[0]].append(word)
print(dict(by_letter))
```

```text
{'m': ['momo', 'milk'], 't': ['tea', 'toast']}
```

### 4.13 UserDict
1. Only `m["x"] = -1`. The other two are built-in methods that store the item directly and bypass your `__setitem__`.
2. `self[item] = price` runs `__setitem__` again, which runs it again, and so on without end (a RecursionError). Use `super().__setitem__(item, price)` or `self.data[item] = price`.

**Your turn:**

```python
# lower_dict.py - every key in small letters
from collections import UserDict

class LowerDict(UserDict):
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

menu = LowerDict(MOMO=180)
menu["Tea"] = 35
print(menu)
```

```text
{'momo': 180, 'tea': 35}
```

(Looking up `menu["MOMO"]` would still fail, because only storing changes the key. Look up with small letters: `menu["momo"]`.)

### 4.14 UserList
1. The slice of a `list` subclass is a plain `list`, and a plain list has no `average()` method, so you get an AttributeError.
2. No. `sum(marks) / len(marks)` is enough. Write a class only when the behaviour is used again and again.

**Your turn:** Inside the class, write `def best(self):` with the body `return max(self.data)`. Then `m[:2].best()` gives 70, because the slice is still a `Marks` object.

### 4.15 UserString
1. UserString's `title()` puts the new text into an object of the same class, `Name`. A `str` subclass would return a plain `str`.
2. (a) `deque(maxlen=20)`: new actions are added at one end, undo takes them from the same end, and the oldest drop off by themselves. (b) `Counter`: it counts each name, and `most_common()` gives the winner.

**Your turn:**

```python
# short_name.py - first name and last initial
from collections import UserString

class Name(UserString):
    def short(self):
        words = self.data.split()
        return f"{words[0]} {words[-1][0]}."

print(Name("sita kumari sharma").title().short())
```

```text
Sita S.
```

`title()` returns a `Name`, so `short()` can be called on the result.

### Practice questions
**Q1.** After `for`, `if` is a filter: it drops items, so the list may be shorter, and no `else` is allowed. Before `for`, `if`/`else` chooses the value of every item, so the length does not change. Example: `[m for m in marks if m >= 40]` keeps passes; `["P" if m >= 40 else "F" for m in marks]` labels all.

**Q2.** `[n for row in [[1, 2], [3], [4, 5]] for n in row if n % 2 == 1]` gives `[1, 3, 5]`.

**Q3.**

```text
1 2
```

The default list is created once, when `def` runs. Both calls append to this same list, so it has one item after the first call and two after the second.

**Q4.** Any two: move a key to either end with `move_to_end()`; remove the first item with `popitem(last=False)`; compare order with `==` between two OrderedDicts.

**Q5.** A `dict` raises a KeyError. A Counter returns 0 and adds nothing. A `defaultdict(int)` returns 0 **and** adds the key with the value 0.

**Q6.** `{"a": 1, "b": 9}` and `{"a": 5, "b": 2}`. A ChainMap writes only to its first dictionary.

**Q7.** Marking points: defaults are evaluated once, at `def` time (1 mark); a mutable default is shared by all calls (1 mark); program with correct output (1 mark); corrected program using `None` (1 mark); why the correction works (1 mark).

Model answer: A default parameter gives a value that is used when the caller passes no argument. Python creates this value only once, when it runs the `def` line, and stores it with the function. If the value is immutable, such as a number, this is harmless. If it is mutable, such as a list, every call that uses the default works on the same object, and changes made by one call are seen by the next.

```python
# lend_both.py - the problem and the correction
def lend(book, card=[]):
    card.append(book)
    return card

print(lend("Python"))
print(lend("Physics"))

def lend_safe(book, card=None):
    if card is None:
        card = []
    card.append(book)
    return card

print(lend_safe("Python"))
print(lend_safe("Physics"))
```

```text
['Python']
['Python', 'Physics']
['Python']
['Physics']
```

In `lend()`, the second call should return only `Physics`, but the shared list still holds `Python`. In `lend_safe()`, the default is `None`, which cannot be changed. The line `card = []` is in the body, so it runs on every call without a card and makes a new list each time. The test is `is None`, not `card or []`, because a caller may pass an empty list and expect it to be filled.

**Q8.** Marking points: sorts by name first (1 mark); sorts by district second with `reverse=True` (1 mark); correct program and output (2 marks); explanation of stability (1 mark).

```python
# district_sort.py - district Z to A, then name A to Z
from operator import itemgetter
people = [("Sita", "Kaski"), ("Om", "Lalitpur"), ("Bal", "Kaski")]
people.sort(key=itemgetter(0))                  # least important: name
people.sort(key=itemgetter(1), reverse=True)    # most important: district
for name, district in people:
    print(district, name)
```

```text
Lalitpur Om
Kaski Bal
Kaski Sita
```

The two keys have different directions, and both are strings, so a minus sign cannot reverse one of them. I therefore sort twice. After the first sort the order is Bal, Om, Sita. The second sort puts Lalitpur before Kaski. Bal and Sita have the same district, so their keys are equal. A stable sort keeps equal items in their earlier order, so Bal stays before Sita. `reverse=True` does not reverse this order of ties. The most important key must be sorted last, because the last sort decides the main order.

**Q9.** Marking points: definition (1 mark); example with access by name (1 mark); comparison with a tuple (1½ marks); comparison with a class (1½ marks).

Model answer: A namedtuple is a tuple class with named fields, created by `namedtuple()` from the `collections` module.

```python
# book_record.py - fields have names and positions
from collections import namedtuple
Book = namedtuple("Book", ["title", "price"])
b = Book("Python", 650)
print(b.title, b[1])
title, price = b
print(b._replace(price=600))
```

```text
Python 650
Book(title='Python', price=600)
```

| Criterion | Plain tuple | namedtuple | Own class |
|---|---|---|---|
| Access | `t[1]` | `b.price` or `b[1]` | `b.price` |
| Can it change? | no | no | yes |
| Readable print | values only | names and values | only if you write it |
| Own methods | no | not in this simple form | yes |
| Code needed | none | one line | several lines |

With a plain tuple, the reader must remember that position 1 is the price. A namedtuple gives the position a name, and it can still be indexed, unpacked, compared and sorted like any tuple. Both are immutable; `_replace()` returns a new object and leaves the old one unchanged. A class needs an `__init__()` method and more lines, but its attributes can change and it can have its own methods and inheritance. I would use a namedtuple for a small fixed record, such as one line of a bill, and a class for something with changing state, such as a bank account.

**Q10.** Marking points: subclass of UserDict (1 mark); `__setitem__` with the test, `raise` and `super()` (2 marks); demonstration with `update()` (1 mark); why `dict` fails (1 mark).

```python
# stock_dict.py - quantities can never be negative
from collections import UserDict

class Stock(UserDict):
    def __setitem__(self, item, qty):
        if qty < 0:
            raise ValueError(f"{item}: quantity {qty} is below 0")
        super().__setitem__(item, qty)

s = Stock(rice=20)
s["dal"] = 15
try:
    s.update(oil=-5)
except ValueError as e:
    print("Error:", e)
print(s)
```

```text
Error: oil: quantity -5 is below 0
{'rice': 20, 'dal': 15}
```

`s[item] = qty` runs `__setitem__`, which I override to test the quantity. The parent's method, called with `super()`, then stores the item in `data`. UserDict's `__init__()` and `update()` also store items with `self[key] = value`, so they pass through the same test, and `oil` is refused. If `Stock` were a subclass of `dict`, only `s["oil"] = -5` would be tested. The built-in `__init__()`, `update()` and `setdefault()` of `dict` store items directly and do not call the overridden method, so the wrong quantity would be saved with no error.

**Q11.** Marking points: list comprehension, syntax, filter and conditional expression with examples (3 marks); building a matrix (2 marks); flattening and the order of the `for` parts (2 marks); dictionary comprehension with an example and the repeated-key rule (2 marks); when a loop is better (1 mark).

Model answer: A comprehension builds a new collection from an iterable in one expression. It is shorter than a loop with `append()`, and the reader sees at once that a new collection is being made.

*List comprehension.* The syntax is `[expression for item in iterable if condition]`. Python takes each item, tests the condition, and if it is true, evaluates the expression and adds the result. The condition is optional. An `if`/`else` may also stand at the front; there it chooses a value and does not drop the item.

```python
# comp_demo.py - the three kinds of comprehension
marks = [78, 35, 91]
print([m for m in marks if m >= 40])
print(["Pass" if m >= 40 else "Fail" for m in marks])

table = [[r * c for c in (1, 2, 3)] for r in (1, 2)]
print(table)
print([n for row in table for n in row])

menu = {"momo": 180, "tea": 35}
print({item: p + 10 for item, p in menu.items()})
```

```text
[78, 91]
['Pass', 'Fail', 'Pass']
[[1, 2, 3], [2, 4, 6]]
[1, 2, 3, 2, 4, 6]
{'momo': 190, 'tea': 45}
```

*Nested list comprehension.* Here the front expression is itself a comprehension in its own brackets. For each `r`, the inner comprehension builds one complete row, so the result is a matrix, a list of lists. The outer loop is written last. This is safer than `[[0] * 3] * 2`, which repeats the same inner list, so that a change in one row appears in every row.

*Flattening* does the opposite. It has only one pair of brackets and two `for` parts: `[n for row in table for n in row]`. They run from left to right, like nested loops, so the outer loop is written first. The result is one plain list. If the two parts are written in the wrong order, `row` is used before it exists and Python raises a NameError.

*Dictionary comprehension.* The syntax is `{key: value for item in iterable if condition}`. It can build a dictionary from two lists with `zip()`, change the values, filter the items, or exchange keys and values. Keys are unique, so if the same key is produced twice, only the last value is kept. Without the colon, the braces build a set.

*When a loop is better.* Use a normal loop when each item needs several statements or `try`/`except`, when you only print and do not need a new collection, or when the comprehension is too long to read easily.

**Q12.** Marking points: for each of five classes, the problem solved (½ mark), an example with output (1 mark) and a mistake to avoid (½ mark).

Model answer: The `collections` module gives containers for jobs where a plain list, tuple or dictionary is slow or needs extra code.

```python
# five_classes.py - five tools from collections
from collections import namedtuple, deque, Counter, defaultdict, ChainMap

Item = namedtuple("Item", ["name", "price"])
tea = Item("tea", 35)
print(tea.price)

last = deque(maxlen=2)
for order in ("momo", "tea", "lassi"):
    last.append(order)
print(last)

print(Counter(["tea", "momo", "tea"]).most_common(1))

groups = defaultdict(list)
for name, course in (("Sita", "BCA"), ("Hari", "BIT"), ("Gita", "BCA")):
    groups[course].append(name)
print(groups["BCA"])

print(ChainMap({"font": 14}, {"font": 12, "theme": "light"})["theme"])
```

```text
35
deque(['tea', 'lassi'], maxlen=2)
[('tea', 2)]
['Sita', 'Gita']
light
```

1. **namedtuple.** In a plain tuple, `t[1]` does not say what it means. A namedtuple gives each position a name, so `tea.price` is clear, but the object is still an immutable tuple. *Mistake:* thinking that `_replace()` changes the object. It returns a new one, which must be stored.

2. **deque.** Removing the first item of a long list is slow, because all the others must move. A deque adds and removes quickly at both ends, so it is right for a queue. With `maxlen`, it keeps only the newest items. *Mistake:* using it for access by position. The middle of a long deque is slow to read, and slicing raises a TypeError.

3. **Counter.** Counting with a dictionary needs a loop and `get(x, 0) + 1`. A Counter counts any iterable of hashable items, and `most_common()` ranks them. *Mistake:* passing a sentence. A string is an iterable of characters, so letters are counted; call `split()` first.

4. **defaultdict.** Grouping with a plain dictionary needs a test for each new key. A defaultdict calls its factory, here `list`, to create the missing value. *Mistake:* reading `groups["BBA"]` only to check it. This adds an empty group; use `in` or `get()`.

5. **ChainMap.** Settings often come from several dictionaries, such as a user's choices and the defaults. A ChainMap searches them in order and returns the first match, without copying. *Mistake:* expecting writes to reach every dictionary. Writing and deleting use only the first one.

**Q13.** Marking points: (a) four suitable containers with reasons (4 marks); (b) splits lines and handles the damaged line (1 mark), correct best seller (1 mark), two-key sort (1 mark), last two orders (1 mark); (c) the key is added, with a correct test (2 marks).

Model answer: (a) **One order:** a namedtuple, because it is a small record that does not change, and `order.amount` is clearer than `row[2]`. **Sales per item:** a Counter, because it counts and ranks with `most_common()`. **Total spent per customer:** a `defaultdict(int)`, because each new customer starts at 0. **Last two orders:** `deque(maxlen=2)`, because older orders drop off by themselves.

(b)

```python
# canteen_report.py - report from lines of text
from collections import Counter, defaultdict, deque, namedtuple

Order = namedtuple("Order", ["name", "item", "amount"])
lines = ["Sita,momo,180", "Hari,tea,35", "Gita,momo",
         "Hari,momo,180", "Sita,tea,35", "Gita,lassi,90"]

orders = []
for line in lines:
    try:
        name, item, amount = line.split(",")
        orders.append(Order(name, item, int(amount)))
    except ValueError:
        print("Skipped:", line)

sold = Counter([o.item for o in orders])
spent = defaultdict(int)
for o in orders:
    spent[o.name] += o.amount
last_two = deque(orders, maxlen=2)

print("Best seller:", sold.most_common(1)[0])
for name, total in sorted(spent.items(), key=lambda p: (-p[1], p[0])):
    print(f"{name:<6}{total:>5}")
print("Last two:", [o.item for o in last_two])
```

```text
Skipped: Gita,momo
Best seller: ('momo', 2)
Hari    215
Sita    215
Gita     90
Last two: ['tea', 'lassi']
```

The damaged line has only two parts, so unpacking it into three names raises a ValueError. An amount that is not a number also raises a ValueError in `int()`, so one `except` handles both. Hari and Sita both spent Rs 215 (180 + 35), so the second part of the key, the name, decides their order.

(c) If Ram has never ordered, `spent["Ram"]` does not raise an error. The defaultdict calls `int()`, stores `"Ram": 0` and returns 0. The test is False, as expected, but Ram is now in `spent`, and a report printed later shows a customer who bought nothing. Use `if "Ram" in spent:` or `if spent.get("Ram", 0) > 0:`, which do not add the key.

## Further reading
- Mark Lutz, *Learning Python* (5th Edition): the material on comprehensions, function arguments and defaults, and on lists, tuples and dictionaries.
- Eric Matthes, *Python Crash Course: A Hands-On, Project-Based Introduction to Programming* (2nd Edition): the material on lists, dictionaries, functions and classes.
- Mark Lutz, *Python Pocket Reference*: a quick reference for comprehension syntax and built-in types.
- The official documentation at docs.python.org: Library Reference, "collections — Container datatypes" and "operator — Standard operators as functions"; "Sorting Techniques" in the HOWTOs; Tutorial, "Data Structures".
