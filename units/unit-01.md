# Unit 1: Python Fundamentals Review

## Learning objectives
By the end of this unit you will be able to:

1. Describe Python's main features and explain why a SyntaxError stops a whole script. *(Remember, Understand)*
2. Choose a list, tuple, set or dictionary for a task and justify the choice. *(Apply, Evaluate)*
3. Clean and rebuild text with slicing and string methods. *(Apply)*
4. Read and convert input, and format output with `sep`, `end`, f-strings, format specifications and `str.format()`. *(Apply)*
5. Predict the value of expressions with arithmetic, logical, membership and identity operators. *(Apply, Analyse)*
6. Trace program flow and explain how indentation forms blocks. *(Understand, Analyse)*
7. Write programs with `if`/`elif`/`else`, `match`, `while`, `for`, `range()`, `break` and `continue`. *(Apply, Create)*

## Before you start
This unit reviews Python I (BT101CO). You should already know:

- Data types, `input()`, `print()` and a first look at f-strings (Python I, Unit 2); operators (Unit 3).
- Decisions and loops (Python I, Unit 4).
- Lists (Python I, Unit 5); tuples, sets and dictionaries (Unit 6).

::: check
1. A user types `25` at `age = input("Age: ")`. What is the type of `age`, and how do you get the number 25 from it?
2. Which values does `range(1, 10, 3)` produce?
3. Which of these can you change after you create them: a list, a tuple, a string?
:::

## The big picture
The college canteen wants a program that reads an order, adds VAT and prints a neat bill with the rupees lined up in columns. Later it will want a window with buttons (Unit 5) and a database of orders (Unit 6). All of these are built from this unit's basics: values, strings, input and output, decisions and loops.

This unit is a brisk review of Python I with two new parts: string methods in depth (topic 1.3) and output formatting (topic 1.5). Read the review parts quickly; slow down for 1.3 and 1.5.

```mermaid
%% caption: Figure 1.1 — Concept map of Unit 1
mindmap
  root((Unit 1))
    Values
      Types and structures
      Strings
    Input and output
      input and print
      Formatting
    Operators
    Program flow
      Indentation
      if and match
      Loops
      break and continue
```

## 1.1 An Introduction to Python
This semester you will build classes, windows, database programs and network programs, all in Python. What exactly happens when you run a `.py` file?

::: definition
**Python** is a high-level, general-purpose, interpreted programming language, created by Guido van Rossum and first released in 1991.

A **script** is a Python program saved in a file with the `.py` extension.

The **compiler** is the part of Python that checks the grammar of the whole file and turns it into **bytecode**: a set of simple, low-level instructions (Python I, Unit 1). The **Python Virtual Machine (PVM)** is the part of Python that runs the bytecode.
:::

| Feature | What it means for you |
|---|---|
| Readable syntax | Indentation, not braces, groups code (topic 1.8) |
| Dynamically typed | A variable has no declared type; the type belongs to the value |
| Large standard library | `sqlite3` (databases), `socket` (networks), `tkinter` (GUIs) come with Python |

Python 2 reached its end of life on 1 January 2020; all code here is Python 3. Outputs come from Python 3.12 and were checked on 3.14 and 3.15 (December 2026). Newer versions may show a few extra lines in an error report. The last line, the error itself, is the same.

```mermaid
%% caption: Figure 1.2 — How Python runs a script
flowchart LR
  A[Source code .py] --> B[Compiler]
  B -->|grammar error| E[SyntaxError, nothing runs]
  B --> C[Bytecode]
  C --> D[Python Virtual Machine]
  D --> F[Output or runtime error]
```

The compiler reads the **whole file** first: a grammar mistake gives a **SyntaxError** and no line runs. A **runtime error** (such as a TypeError) appears only when the PVM reaches the bad line.

::: {.example title="A SyntaxError and a runtime error"}
Two short scripts each have one mistake. Predict what each prints.

```python
# start.py - a bracket is not closed on line 4
print("Start of bill")
total = 540
print("Total:", total
```

```text
  File "start.py", line 4
    print("Total:", total
         ^
SyntaxError: '(' was never closed
```

```python
# bill_error.py - a runtime error happens only when its line runs
print("Start of bill")
plates = 3
print("Total: Rs " + plates * 180)
print("Thank you")
```

```text
Start of bill
Traceback (most recent call last):
  File "bill_error.py", line 4, in <module>
    print("Total: Rs " + plates * 180)
          ~~~~~~~~~~~~~^~~~~~~~~~~~~~
TypeError: can only concatenate str (not "int") to str
```

1. **`start.py`:** the compiler finds the unclosed bracket first, so even the first `print()` never runs.
2. **`bill_error.py`:** line 2 prints; line 4 cannot join a string and an int, so the program stops there.
3. The error report is a **traceback**: read its last line first; the `File` line gives the line number (the full path is shortened here).
:::

::: misconception
"Python is interpreted, so a typo on line 50 lets lines 1 to 49 run first." That is true only for runtime errors. Python compiles the whole file first, so a SyntaxError anywhere stops everything before line 1 runs.
:::

::: keyidea
Python compiles the whole script to bytecode and then the PVM runs it: grammar errors stop everything, runtime errors stop the program at the line where they happen.
:::

::: check
1. A script has 20 lines. Line 15 is `if x > 3` (the colon is missing). How many lines run? Explain.
2. Line 15 of another script is `print(10 / 0)`. Which lines run this time? Explain the difference.
3. Give two features of Python that make it a good choice for this course, which includes GUIs and databases.
:::

## 1.2 Python Data Structures & Data Types
A canteen program stores a menu of prices, a customer's order and the students who ordered today. Should all of these be stored the same way?

::: definition
A **data type** is a kind of value; it decides which values are possible and which operations work on them. Example: `int` (whole numbers).

A **data structure** is a way of organising and storing many values together so they can be used efficiently. Python's four main built-in data structures are the **list**, **tuple**, **set** and **dictionary (dict)**.

A value is **mutable** if it can be changed after it is created, and **immutable** if it cannot.
:::

The simple types `int`, `float`, `complex`, `bool`, `str` and `NoneType` (Python I, Unit 2) are all immutable. The four structures were taught in Python I, Units 5 and 6:

| Criterion | list | tuple | set | dict |
|---|---|---|---|---|
| Literal | `[78, 65, 90]` | `(27.7, 85.3)` | `{5, 7, 12}` | `{"momo": 180}` |
| Keeps order | yes | yes | no | yes (insertion order, Python 3.7+) |
| Access by | index `marks[0]` | index `point[0]` | no index; test with `in` | key `menu["momo"]` |
| Mutable | yes | no | yes | yes |
| Duplicates | allowed | allowed | removed | keys unique; values may repeat |

```python
>>> point = (27.7, 85.3)
>>> point[0] = 28.0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
>>> {12, 5, 12, 7}
{12, 5, 7}
```

The duplicate `12` disappeared. Never rely on the order in which a set prints.

::: {.example title="Choosing structures for a canteen order"}
1. **Menu prices**, looked up by name: a **dict**. **One order**, in sequence, maybe the same item twice: a **list**.
2. **The canteen's location** (latitude, longitude), never changing: a **tuple**. **Students who ordered today**, each once: a **set**.
3. **Compute the bill** by looking up each ordered item:

```python
# order.py - total of one order using a dict of prices
menu = {"veg momo": 150, "chicken momo": 180, "milk tea": 35}
order = ["chicken momo", "milk tea", "milk tea"]
total = 0
for item in order:
    total += menu[item]
print("Items:", len(order))
print("Total: Rs", total)
```

```text
Items: 3
Total: Rs 250
```

180 + 35 + 35 = 250. A set would have kept only one tea, and the bill would be wrong.
:::

::: try
A library stores (a) copies per book title, (b) the ISBNs (book numbers) borrowed today, each once, (c) fixed opening hours `("09:00", "17:00")`. Step 1: (a) is a look-up by title, so a dict. Choose for (b) and (c), with reasons.
:::

::: misconception
"`{}` makes an empty set." It is tempting because `{5, 7}` is a set. But `type({})` is `dict`; make an empty set with `set()`. In the same way, `(5)` is just the int 5; a one-item tuple needs a comma: `(5,)`.
:::

::: keyidea
Choose the structure by the question you will ask: "which position?" (list or tuple), "is it there?" (set), or "what value goes with this key?" (dict); use a tuple when the data must not change.
:::

::: check
1. A program must store the 7 days of the week in order, and they never change. Which structure would you choose and why?
2. What is printed by `len({3, 3, 4, 4, 4})`? Explain.
3. What goes wrong if you store a customer's order in a set?
:::

## 1.3 String Operations in Python
A student types her name as `"  sita KUMARI   sharma "`. The college wants `sita.sharma@college.edu.np`. How do you clean messy text and build new text from it?

::: definition
A **string** (`str`) is an immutable sequence of Unicode characters (**Unicode** is a world standard that gives every character of every writing system a number; Python I, Unit 2), written in quotes: `"Pokhara"` or `'Pokhara'`.

An **index** is the position number of one character. Indexes start at 0 from the left; negative indexes count from the right, starting at -1.

A **slice** `s[start:stop:step]` is a new string made of the characters from index `start` up to, but not including, `stop`, jumping by `step`.

A **method** is a function that belongs to a value and is called with a dot, such as `name.upper()`.
:::

### Indexing and slicing

| Character | P | o | k | h | a | r | a |
|---|---|---|---|---|---|---|---|
| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Negative index | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

```python
>>> city = "Pokhara"
>>> city[0], city[-1]
('P', 'a')
>>> city[0:4]
'Pokh'
>>> city[:4], city[4:]
('Pokh', 'ara')
>>> city[::2]
'Pkaa'
>>> city[::-1]
'arahkoP'
>>> city[2:100]
'khara'
>>> city[7]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: string index out of range
```

A missing `start` means "from the beginning", a missing `stop` "to the end", and step `-1` walks backwards, so `[::-1]` reverses. A slice past the end gives no error; a single index does. Lists follow the same rules (Python I, Unit 5).

### Operators on strings

```python
>>> "Pokhara" + " Lakeside"
'Pokhara Lakeside'
>>> "-" * 12
'------------'
>>> "kha" in "Pokhara"
True
```

`+` joins, `*` repeats, and `in` tests for a **substring** (a string inside another string); case matters.

### Strings are immutable

```python
>>> city = "pokhara"
>>> city[0] = "P"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'str' object does not support item assignment
>>> city = "P" + city[1:]
>>> city
'Pokhara'
```

You cannot change a character in place; build a new string instead. For the same reason, every string method **returns a new string** and leaves the original alone.

### String methods

```python
>>> name = "  sita KUMARI   sharma "
>>> name.strip()
'sita KUMARI   sharma'
>>> name.strip().title()
'Sita Kumari   Sharma'
>>> name.split()
['sita', 'KUMARI', 'sharma']
>>> "milk tea".capitalize(), "Milk Tea".lower(), "Milk Tea".swapcase()
('Milk tea', 'milk tea', 'mILK tEA')
>>> "Rs 1,250".replace(",", "")
'Rs 1250'
>>> "chowmein".find("mein"), "chowmein".find("x")
(4, -1)
>>> "chowmein".index("x")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: substring not found
>>> "2026".isdigit(), "20.5".isdigit(), "Sita".isalpha()
(True, False, True)
```

`name.strip().title()` is **method chaining**: `title()` is called on the string `strip()` returns.

| Group | Method | Result |
|---|---|---|
| Case | `upper()`, `lower()`, `title()`, `capitalize()`, `swapcase()` | changed letter case |
| Cleaning | `strip()`, `lstrip()`, `rstrip()` | spaces removed from both ends, left, right |
| Cleaning | `replace(old, new, count)` | `old` replaced (first `count` times, if given) |
| Searching | `find(sub)`, `index(sub)` | first position; if missing, -1 or ValueError |
| Searching | `count(sub)`, `startswith(p)`, `endswith(s)` | a count; True/False |
| Testing | `isdigit()`, `isalpha()`, `isalnum()`, `isspace()` | True if the string is not empty and every character is a digit / letter / letter-or-digit / space |
| Splitting | `split(sep)` | list of pieces (no `sep`: any whitespace) |
| Joining | `sep.join(strings)` | one string, `sep` between pieces |

### split() and join() are opposites

```python
>>> "2026-12-15".split("-")
['2026', '12', '15']
>>> "/".join(["2026", "12", "15"])
'2026/12/15'
>>> "ram  hari".split()
['ram', 'hari']
>>> "ram  hari".split(" ")
['ram', '', 'hari']
>>> "-".join([1, 2])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: sequence item 0: expected str instance, int found
```

```mermaid
%% caption: Figure 1.3 — split() and join() reverse each other
flowchart LR
  A["'2026-12-15'"] -->|"split('-')"| B["['2026', '12', '15']"]
  B -->|"'/'.join(...)"| C["'2026/12/15'"]
```

`split()` treats any run of spaces as one gap; `split(" ")` cuts at every single space, so two spaces give `''`. `join()` is called on the separator, and every item must be a string.

::: {.example title="Building a college email from a messy name"}
Turn `"  sita KUMARI   sharma "` into `Sita Kumari Sharma` and `sita.sharma@college.edu.np`.

```python
# make_email.py - clean a name and build an email address
raw = "  sita KUMARI   sharma "
parts = raw.split()                      # ['sita', 'KUMARI', 'sharma']
full_name = " ".join(parts).title()      # one space between words
user = (parts[0] + "." + parts[-1]).lower()
email = user + "@college.edu.np"
print(full_name)
print(email)
print("Initials:", parts[0][0].upper() + parts[-1][0].upper())
```

```text
Sita Kumari Sharma
sita.sharma@college.edu.np
Initials: SS
```

1. **`split()`** drops all extra spaces and gives the words; **`" ".join(parts)`** rebuilds the name with single spaces, and **`title()`** fixes the capitals.
2. **`parts[0]` and `parts[-1]`** are the first and last names, however many middle names there are.
3. **`parts[0][0]`** indexes the list, then the string: the first letter of the first word.
:::

::: try
Mask a phone number so only the first two and last two digits show: `"9841234567"` → `98******67`. Step 1: `phone[:2]` gives `"98"`. Step 2: the last two digits are a slice with a negative start. Now complete the expression, using `*` to make the six stars.
:::

::: misconception
"`name.upper()` changes `name`." It is tempting because the method is called *on* `name`, but it returns a new string:

```python
>>> name = "sita"
>>> name.upper()
'SITA'
>>> name
'sita'
>>> name = name.upper()
>>> name
'SITA'
```

To keep the result, assign it: `name = name.upper()`.
:::

::: keyidea
Strings are immutable sequences: index and slice them to read parts, and use methods, which always return a new string, to clean, search, split and join them.
:::

::: check
1. With `s = "Kathmandu"`, write the slice that gives `"mandu"` in two ways: with a positive start and with a negative start.
2. Explain why `"a,b,,c".split(",")` gives four items, one of them empty.
3. You need the position of `"@"` in an email, and the email may not contain one. Would you use `find()` or `index()`? Why?
:::

## 1.4 Simple Input & Output
Every interactive program takes input, processes it and shows output. What are the exact rules for input and output?

::: definition
**`input(prompt)`** shows the `prompt`, waits for the user to type a line and press Enter, and returns that line as a **string**.

**Type conversion** makes a value of one type from another, for example `int("12")` gives `12` and `float("4.5")` gives `4.5`.

**`print(value1, value2, ..., sep=" ", end="\n")`** shows values on the screen. `sep` is the text placed *between* values (a space by default); `end` is the text placed *after* the last value (a newline, `"\n"`, by default).
:::

```mermaid
%% caption: Figure 1.4 — Input, process, output
flowchart LR
  A[Keyboard] -->|input| B[str]
  B -->|int or float| C[Number]
  C --> D[Calculate]
  D -->|print| E[Screen]
```

**`input()` always returns a `str`**, even for digits, so convert before you calculate (Python I, Unit 2).

### sep and end

```python
# sep_end.py - controlling what goes between and after values
print(2026, 12, 15, sep="-")
print("A", "B", "C", sep="")
print("Loading", end="")
print(".", end="")
print(".", end="")
print(" done")
print()
```

```text
2026-12-15
ABC
Loading.. done

```

`end=""` keeps the next output on the same line.

::: {.example title="Two numbers typed on one line"}
Read the length and width of a room in one line and print its area.

```python
# rect.py - two numbers typed on one line
length, width = input("Length and width (m): ").split()
area = float(length) * float(width)
print("Area:", area, "square metres")
```

```text
Length and width (m): 4.5 3
Area: 13.5 square metres
```

1. **`split()`** (topic 1.3) cuts `"4.5 3"` into the strings `"4.5"` and `"3"`, which multiple assignment puts into two names.
2. **`float()`** converts each piece; the pieces are still strings until then.
:::

::: try
Print the date `15/12/2026` from `day, month, year = 15, 12, 2026` with one `print()`, then print `Loading...` on one line using two `print()` calls. Step 1: `print(day, month, year, ...)`; choose the `sep`. Step 2: `print("Loading", end=...)`, then `print("...")`.
:::

::: misconception
"`input()` gives a number when the user types a number." But `input("Age: ") + 1` raises `TypeError: can only concatenate str (not "int") to str`. Convert first: `int(input("Age: ")) + 1`.
:::

::: keyidea
`input()` always returns a string, so convert it; `print()` joins its values with `sep` and finishes with `end`.
:::

::: check
1. Predict the exact output of `print("x", "y", sep="", end="!")` followed by `print("z")`.
2. A user types `4 5 6` at `a, b = input().split()`. What happens and why?
3. Why does `print("Total: Rs", 540)` work but `print("Total: Rs " + 540)` fail?
:::

## 1.5 Simple Output Formatting
A real bill shows `Rs 3,520.00`, not `Rs 3520.0`, with the amounts lined up. Python I showed `.2f`. How do you also control width, alignment and thousands separators?

::: definition
An **f-string** (formatted string literal) is a string with `f` before the quote. Each `{expression}` inside it is replaced by the value of the expression.

A **format specification** is the part after a colon inside the braces, such as `.2f` in `{total:.2f}`. It controls how the value looks. Its main parts, in order, are `[fill][align][width][,][.precision][type]`. Type `f` (**fixed-point**) shows a number with a fixed number of digits after the decimal point.

**Width** is the *minimum* number of characters the value takes; **alignment** is where the value sits inside that width: `<` left, `>` right, `^` centre.
:::

```mermaid
%% caption: Figure 1.5 — Parts of a format specification, e.g. {amount:*>12,.2f}
flowchart LR
  A["fill *"] --> B["align >"] --> C["width 12"] --> D["comma ,"] --> E["precision .2"] --> F["type f"]
```

Every part is optional, but the order is fixed. `{amount:*>12,.2f}` means: fill with `*`, right-align, at least 12 characters, commas, 2 decimals, fixed-point. With `amount = 3520` it gives `****3,520.00`.

### Width and alignment

```python
>>> item, price = "momo", 180
>>> f"[{item:10}]"
'[momo      ]'
>>> f"[{price:10}]"
'[       180]'
>>> f"[{item:>10}]"
'[      momo]'
>>> f"[{item:^10}]"
'[   momo   ]'
>>> f"[{item:*^10}]"
'[***momo***]'
>>> f"[{'Kathmandu':5}]"
'[Kathmandu]'
```

With only a width, **strings go left and numbers go right** (the brackets just show the width). Width is a minimum: a longer value is never cut.

### Numbers: type, precision and separators

| Spec | Meaning | Example | Result |
|---|---|---|---|
| `d` | whole number | `f"{42:d}"` | `42` |
| `05d` | width 5, pad with zeros | `f"{42:05d}"` | `00042` |
| `.2f` | fixed point, 2 decimals | `f"{3.14159:.2f}"` | `3.14` |
| `,` | comma every 3 digits | `f"{1234567:,}"` | `1,234,567` |
| `,.2f` | commas and 2 decimals | `f"{1234567.891:,.2f}"` | `1,234,567.89` |
| `.1%` | multiply by 100, add `%` | `f"{0.4567:.1%}"` | `45.7%` |
| `>10.2f` | right, width 10, 2 decimals | `f"[{541.5:>10.2f}]"` | `[    541.50]` |

A `0` just before the width pads numbers with zeros, placed after any minus sign: `f"{-42:06d}"` gives `-00042`.

```python
>>> total = 3520
>>> f"Total: Rs {total:,.2f}"
'Total: Rs 3,520.00'
>>> f"Per person: Rs {total / 3:.2f}"
'Per person: Rs 1173.33'
```

Any expression can go inside the braces. The `,` groups digits in threes; it cannot write the Nepali lakh style `1,00,000`: `f"{100000:,}"` gives `100,000`.

::: {.interactive file="format-specification.html"}
With the specification `*>12,.2f`, 3520 becomes `****3,520.00`. Predict the text for 1234567.891. How many stars are left, and how many are there if the width is 15? Type the new value on the page and press Step to check.
:::

### str.format(): the older style
Before f-strings (Python 3.6), programmers used the **`str.format()`** method, still common in books. The values come from the method's arguments:

```python
>>> "{} plates of {}".format(3, "momo")
'3 plates of momo'
>>> "{1} before {0}".format("A", "B")
'B before A'
>>> "{name} pays Rs {amt:,.2f}".format(name="Hari", amt=12500)
'Hari pays Rs 12,500.00'
```

Empty `{}` take the arguments in order, `{1}` picks one by position, `{name}` picks a keyword argument; the format specification is the same as in f-strings.

| Criterion | f-string | `str.format()` | `%` operator (oldest) |
|---|---|---|---|
| Example | `f"Rs {x:.2f}"` | `"Rs {:.2f}".format(x)` | `"Rs %.2f" % x` |
| Use it when | writing new code | the template is stored apart from the values | reading old code |

::: {.example title="An aligned canteen bill with VAT"}
Print a party order: 10 veg momo at Rs 150, 6 chicken chowmein at Rs 220 and 20 milk tea at Rs 35, then VAT at 13% and the grand total, with every amount in one column.

```python
# canteen_bill.py - a bill with aligned columns
items = [("Veg momo", 10, 150), ("Chicken chowmein", 6, 220), ("Milk tea", 20, 35)]
print(f"{'Item':<18}{'Qty':>4}{'Rate':>8}{'Amount':>10}")
print("-" * 40)
total = 0
for name, qty, rate in items:
    amount = qty * rate
    total += amount
    print(f"{name:<18}{qty:>4}{rate:>8.2f}{amount:>10,.2f}")
print("-" * 40)
vat = total * 0.13
print(f"{'Total':<30}{total:>10,.2f}")
print(f"{'VAT 13%':<30}{vat:>10,.2f}")
print(f"{'Grand total':<30}{total + vat:>10,.2f}")
```

```text
Item               Qty    Rate    Amount
----------------------------------------
Veg momo            10  150.00  1,500.00
Chicken chowmein     6  220.00  1,320.00
Milk tea            20   35.00    700.00
----------------------------------------
Total                           3,520.00
VAT 13%                           457.60
Grand total                     3,977.60
```

1. **Plan the columns:** 18 + 4 + 8 + 10 = 40 characters, matching `"-" * 40`; the header uses the same widths.
2. **Align:** text left (`<`), numbers right (`>`), so the decimal points line up; `,.2f` adds commas and paisa.
3. **Totals:** the label takes 30 characters (18 + 4 + 8), so each amount lands in the last 10 columns.
4. **Check:** 1,500 + 1,320 + 700 = 3,520; 13% of that is 457.60; grand total 3,977.60.
:::

::: try
Print a mark line for each subject in `marks = [("Python", 78), ("Maths", 64.5)]`: the subject left-aligned in 10 characters and the mark right-aligned in 6 characters with 1 decimal place. Then print the percentage of 142.5 out of 200 with the `%` type and 2 decimal places. Step 1: `for subject, mark in marks:`. Now write the f-strings.
:::

::: misconception
"`.2f` just cuts off the extra digits." In fact it **rounds**: `f"{2.678:.2f}"` gives `'2.68'`. It rounds the exact stored binary value, and 2.675 is stored as slightly less, so `f"{2.675:.2f}"` gives `'2.67'`.
:::

::: keyidea
A format specification `[fill][align][width][,][.precision][type]` after a colon in `{}` controls how a value looks; f-strings and `str.format()` share the same mini-language.
:::

::: check
1. Write an f-string that shows `amount = 1250000` as `Rs 1,250,000.00`.
2. Predict the result of `f"[{'Ram':>6}][{7:<3}]"`.
3. When would you choose `str.format()` over an f-string?
:::

## 1.6 Operators in Python
Fifty momos shared by 7 friends: how many each, how many left? A scholarship needs 80% marks *and* 90% attendance, *or* a quota seat. Each is one expression.

::: definition
An **operator** is a symbol or word that performs an action on values, called **operands**. In `7 + 2`, `+` is the operator and `7` and `2` are the operands.

**Precedence** is the rule that decides which operator is applied first when an expression has several, such as `*` before `+`.
:::

Python I, Unit 3 covered all of these; membership (`in`) and identity (`is`) were met only briefly there, so they get a closer look here:

| Kind | Operators | Example | Result |
|---|---|---|---|
| Arithmetic | `+ - * / // % **` | `7 / 2`, `7 // 2`, `7 % 2`, `2 ** 3` | `3.5`, `3`, `1`, `8` |
| Comparison | `== != < > <= >=` | `10 == 10.0` | `True` |
| Logical | `and or not` | `not (5 > 3)` | `False` |
| Membership | `in`, `not in` | `"a" in "Pokhara"` | `True` |
| Identity | `is`, `is not` | `x is None` | `True` or `False` |

```python
>>> -7 // 2, -7 % 2
(-4, 1)
>>> 2 ** 3 ** 2
512
>>> 12 in [5, 12, 7]
True
>>> "" or "Guest"
'Guest'
```

- `//` (**floor division**) rounds *down*: `-7 // 2` is `-4`, and `-7 == 2 * -4 + 1`. `**` groups from the right: `2 ** 9` is 512. `1 < 5 < 10` means `1 < 5 and 5 < 10`.
- **Membership** (`in`) asks "is this value inside that collection?". **Identity** (`is`) asks "the *same object* in memory?", while `==` compares *values*; use `is` only with `None`.
- `and`/`or` **short-circuit**: they stop once the answer is known and return that operand. `""` counts as false (topic 1.9), so `"" or "Guest"` gives `"Guest"`.

Precedence, highest first: `( )` → `**` → unary `-x` → `* / // %` → `+ -` → bitwise → comparisons, `in`, `is` → `not` → `and` → `or`.

```mermaid
%% caption: Figure 1.6 — Evaluating marks >= 80 and attendance >= 90 or quota
flowchart TD
  A["85 >= 80: True"] --> C["and: False"]
  B["88 >= 90: False"] --> C
  C --> E["or: False"]
  D["quota: False"] --> E
```

::: {.example title="Sharing momos and checking a scholarship"}
```python
# operators_demo.py - floor division, remainder and logical precedence
momos, friends = 50, 7
print("Each friend gets", momos // friends)
print("Left over:", momos % friends)
print("divmod:", divmod(momos, friends))
marks, attendance, quota = 85, 88, False
print("Scholarship:", marks >= 80 and attendance >= 90 or quota)
quota = True
print("With quota seat:", marks >= 80 and attendance >= 90 or quota)
```

```text
Each friend gets 7
Left over: 1
divmod: (7, 1)
Scholarship: False
With quota seat: True
```

1. **`50 // 7`** is 7 (49 fits) and **`50 % 7`** is the 1 left; `divmod()` gives both.
2. **Comparisons first**, then **`and` before `or`**: `True and False or False` is False (Figure 1.6); with a quota seat, `False or True` is True.
:::

::: misconception
"`if choice == 1 or 2:` checks whether `choice` is 1 or 2." Python reads `(choice == 1) or 2`, which for `choice = 5` gives `2`, a true value, so the `if` always runs:

```python
>>> choice = 5
>>> choice == 1 or 2
2
>>> choice in (1, 2)
False
```

Write `choice == 1 or choice == 2`, or better, `choice in (1, 2)`.
:::

::: keyidea
Know the precedence ladder (arithmetic, then comparison, then `not`, `and`, `or`), and add brackets whenever a reader might hesitate.
:::

::: check
1. Evaluate `17 // 5 * 2 + 17 % 5` step by step.
2. Explain why `x is None` is preferred to `x == None` but `a is b` should not be used to compare two numbers.
3. What does `"" or "Anonymous"` give, and why could this be useful for a name typed by a user?
:::

## 1.7 Python Program Flow
Grading 500 students, some lines must repeat and, for each grade, some must be skipped. Who decides which line runs next?

::: definition
**Flow of control** (program flow) is the order in which the statements of a program are executed.

The three basic control structures are **sequence** (statements run one after another), **selection** (a condition chooses which statements run: `if`, `match`) and **repetition** or **iteration** (statements run again and again: `while`, `for`).
:::

```mermaid
%% caption: Figure 1.7 — Sequence, selection and repetition
flowchart LR
  subgraph Sequence
    S1[Step 1] --> S2[Step 2] --> S3[Step 3]
  end
  subgraph Selection
    C1{Condition?} -->|True| T1[Block A]
    C1 -->|False| F1[Block B]
  end
  subgraph Repetition
    L1{Condition?} -->|True| B1[Body] --> L1
    L1 -->|False| X1[Next statement]
  end
```

An `if` skips a block; a loop jumps back to the top of one; in Unit 2 a function call jumps to the function and back. A **trace table** records each variable's value after each step, so you can follow the flow by hand.

::: {.example title="Tracing a loop with a decision inside"}
```python
# trace_even.py - add only the even numbers
total = 0
for n in [4, 7, 2]:
    if n % 2 == 0:
        total += n
print("Sum of even numbers:", total)
```

```text
Sum of even numbers: 6
```

| Step | `n` | `n % 2 == 0` | `total` |
|---|---|---|---|
| start | – | – | 0 |
| pass 1 | 4 | True | 4 |
| pass 2 | 7 | False | 4 |
| pass 3 | 2 | True | 6 |

:::

::: try
Make a trace table for this code and give its output. Step 1: `count = 0`, `x = 10`.

```python
# halving.py - how many times can 10 be halved before it is below 1?
count = 0
x = 10
while x >= 1:
    x = x / 2
    count += 1
print(count, x)
```
:::

::: misconception
"A program runs every line exactly once, top to bottom." Selection skips lines and repetition repeats them: in `trace_even.py`, `total += n` ran twice and was skipped once.
:::

::: keyidea
Every program is built from sequence, selection and repetition; a trace table lets you follow the flow of control step by step.
:::

::: check
1. Name the control structure used by each of: `print()` followed by `input()`; `if`; `for`.
2. In `trace_even.py`, how many times is the condition `n % 2 == 0` tested? Explain.
:::

## 1.8 Indentation
Two scripts have the same lines, but one prints `done` once and the other three times. The difference is four spaces. Why?

::: definition
**Indentation** is the spaces at the start of a line.

A **block** (or **suite**) is a group of statements that belong together, such as the body of an `if` or a loop. A block starts after a line ending in a colon `:` and is made of the following lines indented more than that line.
:::

In C and Java braces `{ }` group statements; in Python **indentation is the grammar** (Python I, Unit 1). PEP 8 (Python Enhancement Proposal 8), the style guide, says 4 spaces per level. The rules:

1. A line ending in `:` (`if`, `for`, `while`, `else`, …) must be followed by an indented block.
2. All lines of a block have the same indentation; the first less-indented line ends it.
3. Nested blocks go one level deeper; an empty block needs `pass`.

::: {.example title="Same lines, different blocks"}
```python
# indent_a.py - print is inside the loop
for i in range(3):
    print("momo")
    print("done")
```

```text
momo
done
momo
done
momo
done
```

```python
# indent_b.py - the second print is outside the loop
for i in range(3):
    print("momo")
print("done")
```

```text
momo
momo
momo
done
```

1. In **`indent_a.py`** both prints are indented under the `for`, so both repeat: 6 lines.
2. In **`indent_b.py`** `print("done")` is back at level 0, so the loop body has ended and it runs once. Print a bill total this way.
:::

An **IndentationError** is a kind of SyntaxError raised when indentation breaks the rules, so no line of the script runs:

```python
# result.py - one line is indented too far
marks = 72
if marks >= 40:
    print("Pass")
      print("Well done")
```

```text
  File "result.py", line 5
    print("Well done")
IndentationError: unexpected indent
```

A missing block gives `expected an indented block`; mixing tabs and spaces gives a **TabError**.

::: misconception
"Mixing tabs and spaces is fine if the code looks straight." Python counts characters, not looks, so you may get a TabError. Set your editor to insert 4 spaces for Tab.
:::

::: keyidea
In Python, indentation is part of the grammar: a colon opens a block, every line of the block has the same indentation, and the first less-indented line ends it.
:::

::: check
1. In `indent_b.py`, how would you change the code so `done` prints after every `momo`?
2. What error do you get if the line after `if marks >= 40:` is not indented, and how many lines of the script run?
3. Explain why the "Well done" line in `result.py` is an error, but the same line indented 4 spaces would be fine.
:::

## 1.9 The if statement and its related statements
A Kathmandu courier has one rate up to 1 kg, another up to 5 kg, a third above. The program must take exactly one path. Which statements let it choose?

::: definition
The **`if` statement** runs a block only when its condition is true. Its related statements are **`elif`** (tested only when all earlier conditions were false), **`else`** (runs when no condition was true), the **nested if** (an `if` inside another block), the **conditional expression** `a if condition else b`, and the **`match` statement** (Python 3.10+), which compares one value with several patterns.

A **condition** is an expression whose result is treated as true or false.
:::

```mermaid
%% caption: Figure 1.8 — An if-elif-else chain takes exactly one path
flowchart TD
  A[weight] --> B0{weight <= 0?}
  B0 -->|True| X[print Invalid weight]
  B0 -->|False| B{weight <= 1?}
  B -->|True| C[charge = 100]
  B -->|False| D{weight <= 5?}
  D -->|True| E[charge = 100 + 40 per extra kg]
  D -->|False| F[charge = 260 + 30 per kg over 5]
  C --> G[print charge]
  E --> G
  F --> G
```

Only the block of the **first** true condition runs. Any value can be a condition: `False`, `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()` and `None` count as **false**; everything else is true.

```python
>>> bool(""), bool("0"), bool(0), bool([]), bool(None)
(False, True, False, False, False)
>>> name = ""
>>> f"Hello, {name}" if name else "Hello, guest"
'Hello, guest'
```

The second example is a conditional expression (Python I, Unit 4): it picks one of two *values*.

::: {.example title="Courier charge with if-elif-else"}
Example rates: up to 1 kg, Rs 100; up to 5 kg, Rs 100 plus Rs 40 for each kg over 1; above 5 kg, Rs 260 plus Rs 30 for each kg over 5.

```python
# courier.py - charge by weight
weight = float(input("Weight (kg): "))
if weight <= 0:
    print("Invalid weight")
elif weight <= 1:
    charge = 100
    print(f"Charge: Rs {charge:.2f}")
elif weight <= 5:
    charge = 100 + (weight - 1) * 40
    print(f"Charge: Rs {charge:.2f}")
else:
    charge = 260 + (weight - 5) * 30
    print(f"Charge: Rs {charge:.2f}")
```

```text
Weight (kg): 3.5
Charge: Rs 200.00
```

```text
Weight (kg): 8
Charge: Rs 350.00
```

1. **Reject bad data first**, then test from small to large: `elif weight <= 5` is reached only when the weight is above 1.
2. **Check:** 3.5 kg gives 100 + 2.5 × 40 = 200; 8 kg gives 260 + 3 × 30 = 350 (Rs 260 is exactly 5 kg).
:::

### The match statement
To compare one value with many fixed choices, `match` is neater than `elif`. `|` means "or"; `_` matches anything.

```python
# menu.py - choose a menu item by number
for choice in ["1", "3", "9"]:
    match choice:
        case "1":
            print(choice, "-> Veg momo")
        case "2" | "3":
            print(choice, "-> Chicken item")
        case _:
            print(choice, "-> Invalid choice")
```

```text
1 -> Veg momo
3 -> Chicken item
9 -> Invalid choice
```

| Criterion | `if`/`elif`/`else` | `match`/`case` | conditional expression |
|---|---|---|---|
| Chooses between | any conditions | fixed patterns of one value | two values |
| Runs | first true block | first matching case | gives a value, not a block |

::: try
Grade marks on an example scale: 80 or more "Distinction", 60 or more "First division", 40 or more "Pass", otherwise "Fail". Test 95, 72, 45 and 30. Step 1: `for marks in [95, 72, 45, 30]:`. Step 2: `if marks >= 80: grade = "Distinction"`. Write the rest, strictest test first.
:::

::: misconception
"The order of `elif` tests does not matter." With `if marks >= 40:` before `elif marks >= 80:`, a student with 95 gets only "Pass". Put the strictest test first.
:::

::: keyidea
An `if`/`elif`/`else` chain runs only the first block whose condition is true, so order the tests carefully; `match` handles many fixed choices of one value.
:::

::: check
1. What does the courier program print for 1 kg, and for 5 kg? Show the working.
2. Explain why `if "0":` runs its block.
3. Rewrite as a conditional expression: `if age >= 18: status = "adult"` / `else: status = "minor"`.
:::

## 1.10 The while loop
Your fee is Rs 80,000 and, suppose, rises 8% a year. When will it pass Rs 100,000? You do not know how many years in advance.

::: definition
A **`while` loop** repeats its block as long as its condition is true. The condition is tested **before** each pass; when it is false, the program continues after the loop.

One run of the loop body is called an **iteration**. An **infinite loop** is a loop whose condition never becomes false.
:::

```mermaid
%% caption: Figure 1.9 — How a while loop runs
flowchart TD
  A[Start] --> B{Condition true?}
  B -->|Yes| C[Run the body]
  C --> D[Update a variable]
  D --> B
  B -->|No| E[Statement after the loop]
```

Use `while` when the number of passes is unknown. Set a variable **before** the loop, test it in the condition, and change it **inside** the body; forget the change and the loop is infinite (Ctrl+C stops it).

::: {.example title="When does the fee pass Rs 100,000?"}
```python
# fee_growth.py - years until the fee passes Rs 100,000
fee = 80000
year = 0
while fee <= 100000:
    year += 1
    fee = fee * 1.08          # suppose an 8% rise each year
    print(f"Year {year}: Rs {fee:,.2f}")
print(f"The fee passes Rs {100000:,} after {year} years.")
```

```text
Year 1: Rs 86,400.00
Year 2: Rs 93,312.00
Year 3: Rs 100,776.96
The fee passes Rs 100,000 after 3 years.
```

1. **Before:** `fee` is 80,000 and `year` 0. **Condition:** loop while the fee is at most 100,000.
2. **Body:** count a year, multiply by 1.08 (8% rise), print with `,.2f` (topic 1.5).
3. **Exit:** after year 3 the fee is 100,776.96, so the condition is false.
:::

::: try
How many times can Rs 5,000 be halved before it is below Rs 100? Step 1: `amount = 5000` and `times = 0`. Step 2: the loop condition is `while amount >= 100:`. Now write the body and the final `print`, and give the answer.
:::

::: misconception
"A `while` loop stops the moment its condition becomes false." It is tested only at the **top** of each pass: in `fee_growth.py` the fee passed 100,000 mid-pass, yet the `print` still ran.
:::

::: keyidea
Use `while` when you do not know how many passes you need: set the variable before the loop, test it at the top, and change it inside the body.
:::

::: check
1. What is wrong with `n = 5` / `while n > 0: print(n)`? How do you fix it?
2. In `fee_growth.py`, what would happen if the line `fee = fee * 1.08` were deleted?
3. How many times does the body of `while x < 10:` run if `x` starts at 10?
:::

## 1.11 The for loop
You want every subject's mark, the total and the best subject: you must visit every item. Which loop fits?

::: definition
An **iterable** is any object that can give its items one at a time: a string, list, tuple, set, dictionary or range.

A **`for` loop** takes each item of an iterable in turn, assigns it to the **loop variable**, and runs the block once for each item.
:::

```mermaid
%% caption: Figure 1.10 — How a for loop runs
flowchart TD
  A[Start] --> B{Another item left?}
  B -->|Yes| C[Loop variable = next item]
  C --> D[Run the body]
  D --> B
  B -->|No| E[Statement after the loop]
```

A `for` loop ends when the items run out. Use `for` when you know what to visit, `while` to loop until something happens.

```python
>>> phone = "984-123-4567"
>>> digits = ""
>>> for ch in phone:
...     if ch.isdigit():
...         digits += ch
...
>>> digits
'9841234567'
>>> for i, name in enumerate(["Ram", "Sita", "Hari"], start=1):
...     print(i, name)
...
1 Ram
2 Sita
3 Hari
```

**`enumerate()`** gives (position, item) pairs; `start=1` counts from 1.

::: {.example title="A mark report from a dictionary"}
```python
# report.py - total, average and best subject
marks = {"Python": 78, "Maths": 64, "English": 85, "Physics": 59}
total = 0
best_subject = ""
best = -1
for subject, mark in marks.items():
    total += mark
    if mark > best:
        best, best_subject = mark, subject
    print(f"{subject:<10}{mark:>4}")
print(f"{'Total':<10}{total:>4}")
print(f"Average: {total / len(marks):.2f}")
print(f"Best: {best_subject} ({best})")
```

```text
Python      78
Maths       64
English     85
Physics     59
Total      286
Average: 71.50
Best: English (85)
```

1. **`marks.items()`** gives (key, value) pairs. The total is 78 + 64 + 85 + 59 = 286; the average 286 / 4 = 71.50.
2. **Running best:** start below any real mark (-1) and replace it when a bigger mark appears.
:::

::: try
`prices = {"momo": 180, "tea": 35, "thukpa": 200, "samosa": 30}`. Print the items that cost more than Rs 100 and their total. Step 1: `total = 0`, then `for item, price in prices.items():`. Write the rest.
:::

::: misconception
"Changing the loop variable changes the list." It is only a name for the current item, so after `for m in marks: m = m + 5` the list is unchanged. Assign by index instead: `marks[i] += 5`.
:::

::: keyidea
A `for` loop visits every item of an iterable once; use `enumerate()` when you also need the position and `.items()` for dictionaries.
:::

::: check
1. How many times does the body of `for ch in "momo":` run, and what is `ch` on the last pass?
2. Would you use `for` or `while` to (a) print every name in a list (b) keep asking for a password until it is correct? Why?
:::

## 1.12 The range statement
You need 1 to 100, every 7th number, or a countdown. How does Python produce number sequences for a `for` loop?

::: definition
**`range()`** creates an immutable sequence of whole numbers from `start` up to, but **not including**, `stop`, jumping by `step`. Its forms are `range(stop)`, `range(start, stop)` and `range(start, stop, step)`; `start` defaults to 0 and `step` to 1.
:::

The syllabus calls it a statement, but `range` is really a built-in type that you call like a function.

| Call | Numbers | Count |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | 5 |
| `range(1, 6)` | 1 2 3 4 5 | 5 |
| `range(2, 11, 3)` | 2 5 8 | 3 |
| `range(10, 0, -3)` | 10 7 4 1 | 4 |
| `range(10, 1)` | none (empty) | 0 |

```python
>>> range(5)
range(0, 5)
>>> len(range(0, 100, 7)), 49 in range(0, 100, 7)
(15, True)
>>> range(0, 1, 0.1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'float' object cannot be interpreted as an integer
```

A range is **lazy**: it stores only `start`, `stop` and `step`, so it prints as `range(0, 5)`; use `list()` to see the numbers. It supports `len()`, indexing and `in`.

::: {.example title="Sum of the multiples of 7 between 100 and 200"}
```python
# multiples.py - multiples of 7 from 100 to 200
nums = range(105, 201, 7)       # 105 = 7 x 15 is the first multiple above 100
total = 0
for n in nums:
    total += n
print("First:", nums[0], "Last:", nums[-1])
print("How many:", len(nums))
print("Sum:", total)
```

```text
First: 105 Last: 196
How many: 14
Sum: 2107
```

1. **Start** at 7 × 15 = 105, the first multiple above 100; **stop** at 201 so 200 is covered; **step** 7.
2. The last value is 196 = 7 × 28, so there are 28 − 15 + 1 = 14. Check: 14 × (105 + 196) / 2 = 2,107.
:::

::: try
Print the even years from 2026 down to 2016, on one line separated by spaces. Step 1: the start is 2026 and the step is -2. Step 2: choose a stop so that 2016 is included. Write the `for` loop, using `end=" "` from topic 1.4.
:::

::: misconception
"`range(1, 10)` includes 10" and "`range(10, 1)` counts down." The stop is never included and the default step is +1, so `range(10, 1)` is empty. Use `range(1, 11)` and `range(10, 0, -1)`.
:::

::: keyidea
`range(start, stop, step)` gives integers from `start` up to but not including `stop`; a negative step counts down.
:::

::: check
1. Write the `range()` call that gives 5, 10, 15, …, 50.
2. How many numbers does `range(3, 30, 4)` give? Check your answer with the last value.
3. Why does `range(0, 1, 0.1)` fail, and what could you loop over instead to get 0.0, 0.1, …, 0.9?
:::

## 1.13 Break & Continue
An ATM gives three PIN tries but stops asking once you are right; a class average must skip absent students. How do you leave a loop early, or skip one pass?

::: definition
**`break`** ends the innermost loop at once; the program continues with the first statement after that loop.

**`continue`** skips the rest of the current pass and goes straight to the next pass of the innermost loop.

A loop's **`else`** block runs only if the loop ended normally, **not** when it was ended by `break`.
:::

```mermaid
%% caption: Figure 1.11 — break leaves the loop; continue goes back to the top
flowchart TD
  A{Next pass?} -->|No| G[After loop]
  A -->|Yes| C{break?}
  C -->|Yes| G
  C -->|No| D{continue?}
  D -->|Yes| A
  D -->|No| E[Rest of body]
  E --> A
```

::: {.example title="An ATM PIN with three tries (break and loop else)"}
```python
# atm_pin.py - at most three tries to enter the PIN
PIN = "4321"
for attempt in range(1, 4):
    entered = input(f"Attempt {attempt}, enter PIN: ")
    if entered == PIN:
        print("PIN correct. Welcome!")
        break
    print("Wrong PIN.")
else:
    print("Card blocked. Contact the bank.")
```

```text
Attempt 1, enter PIN: 1111
Wrong PIN.
Attempt 2, enter PIN: 4321
PIN correct. Welcome!
```

```text
Attempt 1, enter PIN: 1111
Wrong PIN.
Attempt 2, enter PIN: 1234
Wrong PIN.
Attempt 3, enter PIN: 9999
Wrong PIN.
Card blocked. Contact the bank.
```

1. **Correct PIN:** `break` stops asking, and the `else` is skipped.
2. **Three wrong tries:** the loop ends normally, so the `else` blocks the card.
:::

`continue` skips one pass:

```python
# class_average.py - skip absent students (marked -1)
marks = [72, -1, 85, 64, -1, 90]
total = 0
count = 0
for m in marks:
    if m == -1:
        continue          # absent: skip the rest of this pass
    total += m
    count += 1
print(f"Present: {count}, average: {total / count:.2f}")
```

```text
Present: 4, average: 77.75
```

The `-1` values never reach `total += m`: (72 + 85 + 64 + 90) / 4 = 77.75. In nested loops, `break` leaves only the **innermost** loop:

```python
>>> for row in range(1, 4):
...     for col in range(1, 4):
...         if col == 3:
...             break
...         print(row, col)
...
1 1
1 2
2 1
2 2
3 1
3 2
```

| Criterion | `break` | `continue` | `pass` |
|---|---|---|---|
| What it does | leaves the loop | skips to the next pass | nothing (a placeholder) |

::: try
Print the numbers from 1 to 20 that are multiples of 3, but stop the whole loop at the first number greater than 10 that is a multiple of 4. Step 1: `for n in range(1, 21):`. Step 2: `if n > 10 and n % 4 == 0: break`. Now add the `continue` test and the `print`, and give the output.
:::

::: misconception
"`break` inside an `if` leaves the `if`." `break` works on **loops** only: it leaves the loop around the `if`. Outside any loop it is a SyntaxError: `'break' outside loop`.
:::

::: keyidea
`break` leaves the innermost loop and skips its `else`; `continue` skips only the rest of the current pass.
:::

::: check
1. In `atm_pin.py`, what is printed if the correct PIN is typed on the third try?
2. Rewrite `class_average.py` without `continue`, using `if m != -1:`.
3. In the nested-loop example, why are there six lines of output and not two?
:::

## Connections
In Unit 2, a class groups data with the functions (methods) that work on it; `upper()` and `split()` are methods of the `str` class. Unit 2 also opens up how a `for` loop gets its items (iterators and generators). Unit 3 catches the errors met here (TypeError, ValueError, IndexError) with `try`/`except` and reads files, where `strip()` and `split()` do most of the work.

## Summary
- A SyntaxError stops the whole script before it runs; a runtime error stops it at the bad line.
- List: ordered, mutable. Tuple: ordered, immutable. Set: unique, unordered. Dict: key → value. `{}` is an empty dict.
- Strings are immutable; slicing reads parts, and every string method returns a new string.
- `split()` makes a list of strings, `sep.join(list)` rebuilds one; `find()` gives -1 where `index()` raises ValueError.
- `input()` returns a string; `print()` puts `sep` between values. A format specification `[fill][align][width][,][.precision][type]` works in f-strings and `str.format()`.
- `and` comes before `or`, so `x == 1 or 2` is always true.
- Indentation is grammar; only the first true block of an `if`/`elif`/`else` chain runs.
- `range()` excludes its stop; `break` leaves the innermost loop and skips its `else`; `continue` skips one pass.

## Key terms
| Term | Meaning |
|---|---|
| Python Virtual Machine (PVM) | the part of Python that runs bytecode |
| Data structure | a way of organising many values together: list, tuple, set, dict |
| Mutable / immutable | can / cannot be changed after it is created |
| String | an immutable sequence of Unicode characters |
| Index | the position number of a character or item, from 0 (or from -1 at the right) |
| Slice | `s[start:stop:step]`, a new sequence from `start` up to but not including `stop` |
| Method | a function that belongs to a value and is called with a dot |
| f-string | a string starting with `f` in which `{expression}` is replaced by its value |
| Format specification | the part after a colon in `{}` that controls how a value looks |
| Precedence | the rule that decides which operator is applied first |
| Flow of control | the order in which statements are executed |
| Sequence, selection, repetition | the three basic control structures |
| Block (suite) | a group of statements indented under a line ending in `:` |
| Iterable | an object that can give its items one at a time |
| `range()` | an immutable sequence of integers from start up to but not including stop |
| `break` | ends the innermost loop at once |
| `continue` | skips to the next pass of the innermost loop |

## Practice questions

### Short answer
**Q1.** What does it mean that strings are immutable? Show with one example. *[2 marks · Understand]*

**Q2.** With `s = "Biratnagar"`, write the value of `s[2:5]`, `s[-3:]`, `s[::3]` and `s[::-1][:3]`. *[2 marks · Apply]*

**Q3.** Differentiate between `find()` and `index()` with an example. *[2 marks · Understand]*

**Q4.** Write an f-string that prints `amount = 1234567.5` right-aligned in 15 characters with commas and 2 decimal places. *[2 marks · Apply]*

**Q5.** Differentiate between `break` and `continue`. *[2 marks · Understand]*

**Q6.** List the values produced by `range(20, 5, -4)`. *[2 marks · Apply]*

**Q7.** A student writes `if day == "Sat" or "Sun":` to test for a holiday. Why does the block run for every day? Correct it. *[2 marks · Analyse]*

### Medium answer
**Q8.** Compare list, tuple, set and dictionary under at least four criteria, with an example of each. *[5 marks · Understand]*

**Q9.** Explain any five string methods with an example and the output of each. *[5 marks · Apply]*

**Q10.** Write a program that reads a messy full name and a mobile number, then prints the name in title case with single spaces, the initials, and the number masked as `98******67`. Show a sample run. *[5 marks · Apply]* *(links Python I Unit 2)*

**Q11.** Explain the rules of indentation in Python. Give two programs that differ only in indentation and explain their different outputs. *[5 marks · Understand]*

### Long answer
**Q12.** Explain output formatting in Python: `sep` and `end`, f-strings, format specifications and `str.format()`. Write a program that prints an aligned mark sheet for three subjects with the total and percentage. *[10 marks · Apply]*

**Q13.** Explain `while`, `for` and `range()` with flowcharts and examples, then `break`, `continue` and loop `else`, with one program using all three. *[10 marks · Apply]* *(links Python I Unit 4)*

### Application
**Q14.** A junior wrote this hostel mess bill. A student who eats more than 25 days in a month gets a 10% discount; the rate is Rs 150 per day. *[10 marks · Evaluate]*

```python
# mess_bill.py - buggy version
name = input("Name: ")
days = input("Days eaten: ")
rate = 150
if days > 25:
discount = 0.1
else:
    discount = 0
bill = days * rate * (1 - discount)
print("Bill for " + name.upper + ": Rs " + bill)
```

(a) Find every error, say whether Python reports it before the program runs or while it runs, and explain the cause of each. (b) Write a corrected program that prints the bill as `Rs 3,780.00` and show a sample run for Ram, 28 days. (c) Suggest one improvement for wrong input such as `-3` days.

## Answers

### Before you start
1. `age` is the string `"25"`, because `input()` always returns a `str`. Use `int(age)` (or `int(input("Age: "))`) to get the number 25.
2. 1, 4, 7. The next value, 10, is the stop value and is not included.
3. Only the list can be changed. Tuples and strings are immutable.

### 1.1 An Introduction to Python
1. None. The missing colon is a SyntaxError. Python compiles the whole file before running it, so the error is found before line 1 runs.
2. Lines 1 to 14 run, then line 15 raises `ZeroDivisionError`, a runtime error, and the program stops. The grammar is correct, so the program starts; the error appears only when the PVM reaches line 15.
3. Any two of the features in the 1.1 table: the large standard library includes `tkinter` for GUIs and `sqlite3` for databases, so nothing extra is needed; readable syntax (indentation) lets you focus on the new ideas; dynamic typing means no type declarations.

**Your turn:** none in this topic.

### 1.2 Python Data Structures & Data Types
1. A tuple: the days have a fixed order, so you need an ordered sequence, and they never change, so an immutable tuple protects them from accidental change.
2. `2`. A set keeps only unique items, so `{3, 3, 4, 4, 4}` is `{3, 4}`.
3. A set has no order and removes duplicates, so two cups of tea would become one (a wrong bill) and the order of the items would be lost.

**Your turn:** (b) a **set**: each ISBN should be counted once, and you mainly ask "has this book been borrowed today?". (c) a **tuple**: two values in a fixed order that never change.

### 1.3 String Operations in Python
1. `s[4:]` and `s[-5:]` both give `"mandu"`. (`K a t h` are indexes 0 to 3; `m` is index 4 and also index -5.)
2. `split(",")` cuts at every comma. There are three commas, so there are four pieces: `"a"`, `"b"`, `""` (nothing between the two commas) and `"c"`.
3. `find()`. It returns -1 when `"@"` is missing, which you can test with `if`. `index()` would raise a ValueError and stop the program.

**Your turn:** `phone[:2] + "*" * 6 + phone[-2:]` gives `98******67`. `phone[-2:]` is the last two characters, `"67"`.

### 1.4 Simple Input & Output
1. `xy!z`. `sep=""` puts nothing between `x` and `y`; `end="!"` replaces the newline, so `z` follows on the same line.
2. A `ValueError` (`too many values to unpack (expected 2)`; Python 3.14 and newer add `, got 3`): `split()` gives three strings, but there are only two names on the left.
3. With commas, `print()` turns each value into text and puts a space between them. With `+`, Python must first join a `str` and an `int`, which is not allowed, so it raises a TypeError before `print()` is called.

**Your turn:**

```python
# date_print.py - sep between values, end after them
day, month, year = 15, 12, 2026
print(day, month, year, sep="/")
print("Loading", end="")
print("...")
```

```text
15/12/2026
Loading...
```

`sep="/"` replaces the spaces between the numbers; `end=""` stops the newline, so `...` follows `Loading`.

### 1.5 Simple Output Formatting
1. `f"Rs {amount:,.2f}"` gives `Rs 1,250,000.00`.
2. `[   Ram][7  ]`. `'Ram'` is right-aligned in 6 characters (3 spaces first); `7` is left-aligned in 3 characters (2 spaces after).
3. When the template is stored separately from the values, for example a message read from a file or reused with different values, or when you must work with older code. An f-string needs the values when the string is written.

**Your turn:**

```python
# marks_line.py - aligned mark lines and a percentage
marks = [("Python", 78), ("Maths", 64.5)]
for subject, mark in marks:
    print(f"{subject:<10}{mark:>6.1f}")
print(f"Percentage: {142.5 / 200:.2%}")
```

```text
Python      78.0
Maths       64.5
Percentage: 71.25%
```

142.5 / 200 = 0.7125. The `%` type multiplies by 100 and adds the percent sign, giving 71.25%. `.1f` shows 78 as `78.0`, so both marks have one decimal place and line up.

### 1.6 Operators in Python
1. `17 // 5` = 3; `3 * 2` = 6; `17 % 5` = 2; `6 + 2` = 8. (`//`, `*` and `%` share one level and go left to right; `+` comes last.)
2. There is only one `None` object, so `is None` tests exactly the right thing and is fast. Two equal numbers may be two different objects in memory, so `a is b` can be False even when `a == b` is True; compare values with `==`.
3. `"Anonymous"`. The empty string counts as false, so `or` returns its second operand. `name = input("Name: ") or "Anonymous"` gives a default when the user just presses Enter.

**Your turn:** none in this topic.

### 1.7 Python Program Flow
1. `print()` followed by `input()`: sequence. `if`: selection. `for`: repetition.
2. Three times, once for each item of `[4, 7, 2]`. The test is inside the loop body, which runs once per item.

**Your turn:**

| Pass | `x` before | `x >= 1` | `x` after | `count` |
|---|---|---|---|---|
| 1 | 10 | True | 5.0 | 1 |
| 2 | 5.0 | True | 2.5 | 2 |
| 3 | 2.5 | True | 1.25 | 3 |
| 4 | 1.25 | True | 0.625 | 4 |
| – | 0.625 | False | – | – |

```text
4 0.625
```

### 1.8 Indentation
1. Indent `print("done")` by 4 spaces, so it is inside the loop body together with `print("momo")` (this is `indent_a.py`).
2. `IndentationError: expected an indented block after 'if' statement on line 3`. It is a SyntaxError, found while compiling, so no line of the script runs.
3. `print("Well done")` has 6 spaces while the block it follows has 4. No line ending in `:` opens a new block there, so an extra indent is not allowed. With 4 spaces it would be the second line of the `if` block, and the program would print both lines.

**Your turn:** none in this topic.

### 1.9 The if statement and its related statements
1. 1 kg: `weight <= 1` is True, so the charge is Rs 100.00. 5 kg: the first two tests are False, `weight <= 5` is True, so 100 + (5 − 1) × 40 = 100 + 160 = Rs 260.00.
2. `"0"` is a string with one character, so it is not empty, and every non-empty string counts as true. Only `""` is false.
3. `status = "adult" if age >= 18 else "minor"`.

**Your turn:**

```python
# grade.py - strictest test first
for marks in [95, 72, 45, 30]:
    if marks >= 80:
        grade = "Distinction"
    elif marks >= 60:
        grade = "First division"
    elif marks >= 40:
        grade = "Pass"
    else:
        grade = "Fail"
    print(marks, grade)
```

```text
95 Distinction
72 First division
45 Pass
30 Fail
```

Each mark gets only the first true test: 95 stops at `>= 80`, 72 fails it but passes `>= 60`.

### 1.10 The while loop
1. `n` never changes, so `n > 0` stays true: an infinite loop that prints 5 forever. Add `n -= 1` inside the body.
2. `fee` would never change, so `fee <= 100000` would stay true forever: an infinite loop printing `Year 1`, `Year 2`, … with the fee stuck at Rs 80,000.00.
3. Zero times. The condition `10 < 10` is false at the first test, so the body is skipped.

**Your turn:**

```python
# halve.py - how many halvings until below Rs 100?
amount = 5000
times = 0
while amount >= 100:
    amount = amount / 2
    times += 1
print(times, amount)
```

```text
6 78.125
```

5000 → 2500 → 1250 → 625 → 312.5 → 156.25 → 78.125: six halvings.

### 1.11 The for loop
1. Four times, once per character. On the last pass, `ch` is `"o"`.
2. (a) `for`: you are visiting every item of a known collection. (b) `while`: you do not know how many tries the user will need, so you loop until a condition (correct password) is met.

**Your turn:**

```python
# costly.py - items above Rs 100 and their total
prices = {"momo": 180, "tea": 35, "thukpa": 200, "samosa": 30}
total = 0
for item, price in prices.items():
    if price > 100:
        print(item, price)
        total += price
print("Total:", total)
```

```text
momo 180
thukpa 200
Total: 380
```

### 1.12 The range statement
1. `range(5, 51, 5)`. Any stop from 51 to 55 works; 51 is the clearest.
2. Seven: 3, 7, 11, 15, 19, 23, 27. The next value, 31, is past the stop. Check: 3 + 6 × 4 = 27 is the 7th value.
3. `range()` accepts only integers, so a float step raises a TypeError. Loop over integers and divide: `for i in range(10): x = i / 10`.

**Your turn:**

```python
# even_years.py - even years from 2026 down to 2016
for year in range(2026, 2015, -2):
    print(year, end=" ")
print()
```

```text
2026 2024 2022 2020 2018 2016 
```

The stop must be past 2016 in the counting direction, so 2015 (or 2014) is used. Each year is followed by a space because of `end=" "`, and the final `print()` ends the line.

### 1.13 Break & Continue
1. Two lines of `Wrong PIN.` after the first two tries, then `PIN correct. Welcome!`. The `break` skips the `else`, so the card is not blocked.
2. Replace the `if`/`continue` with:

```python
# class_average2.py - the same result without continue
marks = [72, -1, 85, 64, -1, 90]
total = 0
count = 0
for m in marks:
    if m != -1:
        total += m
        count += 1
print(f"Present: {count}, average: {total / count:.2f}")
```

```text
Present: 4, average: 77.75
```

3. `break` leaves only the inner loop. Each of the three passes of the outer loop starts the inner loop again, which prints `col` 1 and 2 before breaking at 3. So 3 × 2 = 6 lines.

**Your turn:**

```python
# multiples3.py - multiples of 3, stopping at the first n > 10 divisible by 4
for n in range(1, 21):
    if n > 10 and n % 4 == 0:
        break
    if n % 3 != 0:
        continue
    print(n)
```

```text
3
6
9
```

The loop stops at 12 (greater than 10 and divisible by 4) before 12 is printed. 11 is not a multiple of 3, so it is skipped.

### Practice questions
**Q1.** An immutable object cannot be changed after it is created. With `s = "momo"`, `s[0] = "M"` raises `TypeError: 'str' object does not support item assignment`. To change it, build a new string: `s = "M" + s[1:]` gives `"Momo"`.

**Q2.** `s[2:5]` is `"rat"`; `s[-3:]` is `"gar"`; `s[::3]` is `"Baar"` (indexes 0, 3, 6, 9); `s[::-1][:3]` is `"rag"`.

**Q3.** Both return the position of the first occurrence of a substring. If it is missing, `find()` returns -1 but `index()` raises a ValueError. Example: `"chowmein".find("x")` gives -1, while `"chowmein".index("x")` raises `ValueError: substring not found`.

**Q4.** `print(f"{amount:>15,.2f}")` prints `   1,234,567.50` (12 characters, so 3 spaces before).

**Q5.** `break` ends the innermost loop at once, and the loop's `else` block does not run. `continue` skips only the rest of the current pass, and the loop goes on with the next pass.

**Q6.** 20, 16, 12, 8. The next value, 4, is past the stop value 5 when counting down.

**Q7.** `and`/`or` are applied after `==`, so Python reads `(day == "Sat") or "Sun"`. When `day` is not `"Sat"`, the result is `"Sun"`, a non-empty string, which counts as true. Correct: `if day == "Sat" or day == "Sun":` or `if day in ("Sat", "Sun"):`.

**Q8.** Marking points:

- Correct definition of each structure with an example literal (2 marks; ½ each).
- Order: list, tuple, dict (insertion order) are ordered; set is not (½ mark).
- Mutability: list, set, dict mutable; tuple immutable (1 mark).
- Duplicates: allowed in list and tuple; removed in a set; dict keys unique (1 mark).
- Access: index for list and tuple, key for dict, only `in` for set (½ mark).

Model answer: Python has four built-in data structures. A **list**, such as `marks = [78, 65, 90]`, is an ordered, mutable sequence: you can read `marks[0]`, and change it with `marks[0] = 80`. Duplicates are allowed. A **tuple**, such as `point = (27.7, 85.3)`, is also ordered and indexed, but immutable: `point[0] = 28` raises a TypeError, so it suits fixed records. A **set**, such as `rolls = {5, 7, 12}`, stores unique items with no order and no index; `{12, 5, 12}` keeps only one 12, and you test membership with `12 in rolls`. An empty set is `set()`, not `{}`. A **dictionary**, such as `menu = {"momo": 180, "tea": 35}`, maps unique keys to values; you read a value by key, `menu["momo"]`, add one with `menu["thukpa"] = 200`, and since Python 3.7 it keeps insertion order.

| Criterion | list | tuple | set | dict |
|---|---|---|---|---|
| Ordered | yes | yes | no | yes |
| Mutable | yes | no | yes | yes |
| Duplicates | yes | yes | no | keys no |
| Access | index | index | `in` | key |

Choose a list for a growing order, a tuple for fixed data, a set for unique items, and a dict for look-ups by name.

**Q9.** Marking points: five methods, each with a correct description (½ mark) and a correct example with output (½ mark).

Model answer (any five):

```python
>>> "  Pokhara  ".strip()
'Pokhara'
>>> "milk tea".upper()
'MILK TEA'
>>> "Rs 1,250".replace(",", "")
'Rs 1250'
>>> "2026-12-15".split("-")
['2026', '12', '15']
>>> "/".join(["2026", "12", "15"])
'2026/12/15'
>>> "chowmein".find("mein")
4
```

`strip()` removes spaces from both ends, which is useful for typed input. `upper()` returns a copy in capital letters; `lower()`, `title()` and `capitalize()` change case in other ways. `replace(old, new)` returns a copy with every `old` replaced by `new`, here removing the comma so the text can be converted to a number. `split(sep)` breaks a string into a list of strings at each `sep`; with no argument it splits on any run of whitespace. `join()` is the opposite: it is called on the separator and joins a list of strings. `find(sub)` gives the index of the first `sub`, or -1 if it is missing. All of them return a new string (or list or number) and leave the original unchanged, because strings are immutable.

**Q10.** Marking points: reads both inputs (1 mark); cleans the name with `split()`, `join()` and `title()` (1 mark); initials from the first letter of each word (1 mark); masks the number with slicing (1 mark); correct sample run (1 mark).

```python
# id_card.py - clean a name, make initials, mask a number
raw = input("Full name: ")
phone = input("Mobile: ")
words = raw.split()
name = " ".join(words).title()
initials = ""
for w in words:
    initials += w[0].upper()
masked = phone[:2] + "*" * (len(phone) - 4) + phone[-2:]
print("Name:", name)
print("Initials:", initials)
print("Mobile:", masked)
```

```text
Full name:   ram bahadur THAPA 
Mobile: 9841234567
Name: Ram Bahadur Thapa
Initials: RBT
Mobile: 98******67
```

`split()` removes all extra spaces and gives the words; `" ".join(words)` rebuilds the name with single spaces and `title()` fixes the capitals. The loop takes `w[0]`, the first character of each word. `len(phone) - 4` stars keep the mask correct for any length; for 10 digits that is 6 stars.

**Q11.** Marking points: indentation defines blocks (1 mark); rules: colon opens a block, same indentation within a block, block ends at a smaller indent, 4 spaces by PEP 8, no tab/space mixing (2 marks); two programs with outputs (1 mark); explanation of the difference (1 mark).

Model answer: In Python, indentation (the spaces at the start of a line) is part of the grammar; it decides which statements form a block. A line ending in a colon, such as `if`, `for`, `while` or `else`, must be followed by an indented block. All lines of a block must have the same indentation, and the block ends at the first line indented less. Blocks may nest. PEP 8 (Python Enhancement Proposal 8), the style guide, recommends 4 spaces per level, and tabs and spaces must not be mixed. Breaking the rules gives an IndentationError (or TabError), a kind of SyntaxError, so no line runs. Example: in `indent_a.py`, both `print("momo")` and `print("done")` are indented under `for i in range(3):`, so both are in the loop and the output is `momo`, `done` three times (6 lines). In `indent_b.py`, `print("done")` starts at the left edge, so it is after the loop: the output is `momo` three times, then `done` once. The statements are identical; only the indentation changes the flow of control.

**Q12.** Marking points:

- `print()` with `sep` and `end`, with an example and its output (2 marks).
- f-strings: `f` prefix, expressions in `{}` (1 mark).
- Format specification: the order `[fill][align][width][,][.precision][type]`, the meaning of `<`, `>`, `^`, width as a minimum, `,`, `.2f`, `%`, with examples (3 marks).
- `str.format()` with positional, numbered and named fields, and a comparison with f-strings (1 mark).
- Mark sheet program with aligned columns, total and percentage, and correct output (3 marks).

Model answer: `print()` shows values on the screen. By default it puts a space between values (`sep=" "`) and a newline after the last one (`end="\n"`). For example, `print(2026, 12, 15, sep="-")` prints `2026-12-15`, and `print("Loading", end="")` keeps the next output on the same line.

An f-string starts with `f`; each `{expression}` in it is replaced by its value, for example `f"Total: Rs {total}"`. After a colon inside the braces you can add a format specification. Its parts, in order, are fill, align, width, grouping, precision and type, and each is optional. The width is the minimum number of characters; a longer value is not cut. With only a width, strings are left-aligned and numbers right-aligned; `<`, `>` and `^` force left, right and centre, and a fill character such as `*` replaces the spaces: `f"[{'momo':*^10}]"` gives `[***momo***]`. The type `f` with a precision such as `.2f` gives a fixed number of decimals, rounding the value: `f"{3.14159:.2f}"` gives `3.14`. A comma adds thousands separators: `f"{1234567.891:,.2f}"` gives `1,234,567.89`. The `%` type multiplies by 100 and adds a percent sign: `f"{0.4567:.1%}"` gives `45.7%`. `d` formats whole numbers, and `05d` pads with zeros to `00042`.

The older `str.format()` method uses the same specifications, but the values are passed as arguments: `"{} plates of {}".format(3, "momo")` fills the braces in order, `"{1} before {0}".format("A", "B")` picks arguments by number, and `"{name} pays Rs {amt:,.2f}".format(name="Hari", amt=12500)` gives `Hari pays Rs 12,500.00`. f-strings are easier to read because each value sits where it appears; `str.format()` is useful when the template is stored apart from the values.

```python
# marksheet.py - an aligned mark sheet
marks = [("Python", 78), ("Mathematics", 64), ("English", 85)]
print(f"{'Subject':<14}{'Full':>6}{'Marks':>7}")
print("-" * 27)
total = 0
for subject, mark in marks:
    total += mark
    print(f"{subject:<14}{100:>6}{mark:>7}")
print("-" * 27)
print(f"{'Total':<14}{300:>6}{total:>7}")
print(f"Percentage: {total / 300:.2%}")
```

```text
Subject         Full  Marks
---------------------------
Python           100     78
Mathematics      100     64
English          100     85
---------------------------
Total            300    227
Percentage: 75.67%
```

The subject column is 14 characters, left-aligned; the full marks and marks are right-aligned in 6 and 7 characters, so the numbers line up. The total is 78 + 64 + 85 = 227, and 227 / 300 = 0.75666…, shown by `.2%` as 75.67%.

**Q13.** Marking points:

- `while`: condition tested before each pass, used when the number of passes is unknown; flowchart; example (2 marks).
- `for`: visits each item of an iterable; flowchart; example (2 marks).
- `range()`: three forms, stop excluded, negative step (2 marks).
- `break`, `continue` and loop `else`, each explained (2 marks).
- Program using all three, with correct output (2 marks).

Model answer: A `while` loop repeats its block as long as its condition is true. The condition is tested before every pass, so if it is false at the start the body never runs. It needs a variable set before the loop and changed inside it, otherwise it becomes infinite. It suits loops where the number of passes is not known, such as finding how many years an 8% rise takes to lift a Rs 80,000 fee past Rs 100,000 (3 years). Flowchart: Start → condition? → (true) body → back to condition; (false) → next statement (Figure 1.9).

A `for` loop takes each item of an iterable (string, list, tuple, set, dict, range) in turn, assigns it to the loop variable and runs the body. It stops by itself when the items run out. For example, `for subject, mark in marks.items():` visits every subject in a dictionary. Flowchart: another item left? → (yes) take it, run body, repeat; (no) → next statement (Figure 1.10).

`range(start, stop, step)` produces integers from `start` up to but not including `stop`. `range(5)` gives 0 to 4; `range(1, 6)` gives 1 to 5; `range(2, 11, 3)` gives 2, 5, 8; `range(10, 0, -3)` gives 10, 7, 4, 1. It is lazy, storing only the three numbers, and it accepts only integers.

`break` ends the innermost loop at once. `continue` skips the rest of the current pass and starts the next one. A loop's `else` block runs only when the loop ends normally, not after a `break`, which makes it ideal for searches.

```python
# find_roll.py - search a class list, skipping empty seats
seats = [101, 0, 105, 0, 112, 118]
wanted = 112
for roll in seats:
    if roll == 0:
        continue              # empty seat: nothing to check
    if roll == wanted:
        print("Found", wanted)
        break
else:
    print(wanted, "is absent")
```

```text
Found 112
```

`continue` skips the empty seats (0). When 112 is reached, `break` ends the loop, so the `else` does not run. If `wanted` were 120, the loop would end normally and print `120 is absent`.

**Q14.** Marking points:

- (a) Four errors found and classified (4 marks): the unindented `discount = 0.1` line is an IndentationError, found before the program runs, so no line runs; `days > 25` compares a `str` with an `int`, a TypeError while running; `name.upper` without brackets is the method itself, not the upper-case string, and joining it with `+` is a TypeError; `"..." + bill` joins a str and a number, a TypeError (and `days * rate` would repeat the string).
- (b) Corrected program with `int()` conversion, correct indentation, `name.upper()` and an f-string with `,.2f`; correct sample run (4 marks).
- (c) A sensible validation improvement (2 marks).

Model answer: (a) First, the line `discount = 0.1` is not indented under `if days > 25:`. That is an IndentationError: "expected an indented block after 'if' statement on line 5". It is a kind of SyntaxError, so Python reports it while compiling, before any line runs; the user is not even asked for a name. If it is fixed, three runtime errors remain, and Python reports only the first one it reaches. `days` comes from `input()`, so it is a string, and `days > 25` raises `TypeError: '>' not supported between instances of 'str' and 'int'`. If that is fixed but `days` stays a string, `days * rate` would repeat the text 150 times instead of multiplying. In the `print` line, `name.upper` has no brackets, so it is the method object, not the upper-case name, and `"Bill for " + name.upper` raises a TypeError. Finally, `bill` is a number, and `": Rs " + bill` cannot join a string and a number.

(b)

```python
# mess_bill_fixed.py - hostel mess bill
name = input("Name: ")
days = int(input("Days eaten: "))
rate = 150
if days > 25:
    discount = 0.1
else:
    discount = 0
bill = days * rate * (1 - discount)
print(f"Bill for {name.upper()}: Rs {bill:,.2f}")
```

```text
Name: Ram
Days eaten: 28
Bill for RAM: Rs 3,780.00
```

Check: 28 × 150 = 4,200; 10% off gives 4,200 × 0.9 = 3,780.00. The discount could also be one line, `discount = 0.1 if days > 25 else 0`.

(c) Validate the days with a `while` loop before calculating, so impossible values are rejected:

```python
# days_check.py - keep asking until days is 0 to 31
days = int(input("Days eaten: "))
while days < 0 or days > 31:
    print("Days must be from 0 to 31.")
    days = int(input("Days eaten: "))
print("OK:", days)
```

```text
Days eaten: -3
Days must be from 0 to 31.
Days eaten: 28
OK: 28
```

Typed text such as `abc` would still raise a ValueError in `int()`; Unit 3 shows how to catch it with `try`/`except`.

## Further reading
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the parts on Python's core types (numbers, strings, lists, dictionaries, tuples, sets), on statements and syntax (`if`, `while`, `for`, indentation) and on how Python runs programs.
- Eric Matthes, *Python Crash Course: A Hands-On, Project-Based Introduction to Programming* (2nd Edition, No Starch Press): the early chapters on variables and simple data types (strings and their methods, f-strings), lists, `if` statements, dictionaries, and user input with `while` loops.
- Al Sweigart, *Automate the Boring Stuff with Python* (2nd Edition, No Starch Press): the material on flow control and on manipulating strings (slicing, `split()`, `join()`, `strip()`, case methods).
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a quick reference for string methods, the format specification and the statements reviewed here.
- The official documentation at docs.python.org: Tutorial, "An Informal Introduction to Python", "More Control Flow Tools" and "Input and Output"; Library Reference, "Built-in Types" (string methods, `range`) and "string — Common string operations" (Format Specification Mini-Language).
