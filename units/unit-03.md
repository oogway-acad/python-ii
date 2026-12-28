# Unit 3: Exception Handling and File Handling

## Learning objectives
By the end of this unit you will be able to:

1. Classify an error as a syntax error, an exception or a logic error, and read a traceback. *(Understand, Analyse)*
2. Trace and write `try` statements with `except`, `else` and `finally`. *(Apply, Analyse)*
3. Handle several exceptions with separate clauses or a tuple, in the correct order. *(Apply)*
4. Raise exceptions, and write your own exception class that carries data. *(Create)*
5. Choose a file mode and encoding for a task and justify the choice. *(Evaluate)*
6. Read, write, append to and update UTF-8 text files, including Nepali text. *(Apply)*
7. Handle file exceptions, and explain how `with` closes a file even after an error. *(Apply, Understand)*

## Before you start
You should already know:

- Opening, reading, writing and appending to text files, and `try` with one `except` (Python I, Unit 7).
- Runtime errors, loops, f-strings, `strip()` and `split()` (Unit 1).
- Classes, `__init__`, inheritance and `super()`, and that exceptions are classes in a family tree, including simple ones of your own (Unit 2).

::: check
1. What does `"tea,35\n".strip().split(",")` give?
2. (Python I, Unit 7) Which mode empties an existing file, `"w"` or `"a"`?
3. (Unit 2) `class Cat(Animal):` is defined. Is a `Cat` object also an `Animal`?
:::

## The big picture
On result day the college program reads 500 marks from a file. Line 312 says `absent` instead of a number, and the program crashes: 188 students get no result because of one word. A good program expects trouble. It skips the bad line, reports it and carries on.

This unit teaches both halves of that program: **exception handling** (topics 3.1 to 3.4) and **file handling** (3.5 to 3.7). Topics 3.8 and 3.9 join them. Python I gave you a first look at both; here you go deeper.

```mermaid
%% caption: Figure 3.1 — Concept map of Unit 3
mindmap
  root((Unit 3))
    Errors
      Syntax, runtime, logic
      Traceback
    Handling
      try and except
      else and finally
      Several exceptions
    Raising
      raise
      Own exception class
    Files
      Modes and encoding
      Read, write, append
    Safe files
      File exceptions
      with statement
```

## 3.1 Errors
Your program can fail in three ways: it never starts, it stops halfway, or it finishes with a wrong answer. Which is the most dangerous?

::: definition
A **syntax error** breaks the grammar of Python. It is found before any line runs.

An **exception** is an error that happens while the program runs (a runtime error). Python creates an **exception object** that describes it.

A **logic error** is a mistake in the programmer's thinking: the program runs, but its answer is wrong.
:::

| Criterion | Syntax error | Exception | Logic error |
|---|---|---|---|
| Found | before running | while running | by testing the output |
| Message from Python | yes | yes, a traceback | none |
| Example | missing `:` | `10 / 0` | wrong formula |
| Cure | correct the code | correct it, or handle it with `try` | test with known answers |

The logic error is the most dangerous, because nothing warns you:

```python
# average_bug.py - runs without a message, but the answer is wrong
maths = 70
science = 90
print("Average:", maths + science / 2)
```

```text
Average: 115.0
```

The average of 70 and 90 is 80. Division happens first, so the code needs brackets: `(maths + science) / 2`.

### Common exceptions

| Exception | Cause | Example |
|---|---|---|
| ZeroDivisionError | dividing by zero | `10 / 0` |
| ValueError | right type, unsuitable value | `int("ten")` |
| TypeError | wrong type for the operation | `"Rs " + 50` |
| NameError | the name does not exist | `totl` |
| IndexError | no such position in a sequence | `[1, 2][5]` |
| KeyError | no such key in a dictionary | `{"momo": 180}["tea"]` |
| AttributeError | the object has no such attribute or method | `"momo".push()` |
| FileNotFoundError | the file to read does not exist | `open("no_file.txt")` |

### Reading a traceback
An exception that is not handled inside a function passes to the code that called the function, then to *its* caller, and so on. We say it **propagates**. If nobody handles it, the program stops and Python prints a traceback.

::: {.example title="Finding the cause in a traceback"}
```python
# fee_call.py - the error happens two calls deep
def per_month(total, months):
    return total / months

def show_fee(name, total, months):
    print(name, per_month(total, months))

show_fee("Sita", 60000, 12)
show_fee("Ram", 60000, 0)
```

```text
Sita 5000.0
Traceback (most recent call last):
  File "fee_call.py", line 9, in <module>
    show_fee("Ram", 60000, 0)
  File "fee_call.py", line 6, in show_fee
    print(name, per_month(total, months))
                ^^^^^^^^^^^^^^^^^^^^^^^^
  File "fee_call.py", line 3, in per_month
    return total / months
           ~~~~~~^~~~~~~~
ZeroDivisionError: division by zero
```

1. **Last line first:** it names the exception and its message.
2. **The entry just above it** shows where it happened: line 3.
3. **Go upwards** to see who called whom. Line 3 is correct; the bad value `0` came from line 9.
:::

(The notes show Python 3.12 and shorten the file path. Newer versions may draw more `~~~^^^` marks.)

::: misconception
"The line named in the traceback is always the line to correct." It is where Python *noticed* the problem. The cause may be earlier, as with the `0` on line 9.
:::

::: keyidea
Syntax errors stop a program from starting, exceptions stop it while it runs, and logic errors do not stop it at all.
:::

::: check
1. Classify each: (a) `print("Hi"` (b) `int("12.5")` (c) an area computed as `length + width`.
2. Which exception does `marks["Hari"]` raise if the dictionary has no key `"Hari"`?
3. In `fee_call.py`, why is `End` not printed if you add `print("End")` as the last line?
:::

## 3.2 Exception handling with try
A user types `four` instead of `4`. Must the whole program die? In Python I you caught one exception with `try` and `except`. The full statement has two more parts.

::: definition
**Exception handling** means responding to an exception so that the program can continue or end cleanly.

- **`try`**: the code that may fail.
- **`except SomeError as e`**: the **handler**. It runs only if that exception happens in the `try` block. `e` is the exception object; `print(e)` shows its message.
- **`else`**: runs only if the `try` block finished with no exception.
- **`finally`**: runs always, error or not. Use it for **cleanup**, such as closing a file.
:::

The order is fixed: `try`, `except`, `else`, `finally`. A `try` needs at least one `except` or a `finally`; an `else` needs an `except`.

```mermaid
%% caption: Figure 3.2 — Paths through try, except, else and finally
flowchart TD
  A[Run try block] --> B{Exception?}
  B -->|No| C[Run else block]
  B -->|Yes| D{Matching except?}
  D -->|Yes| E[Run that except block]
  D -->|No| F[Run finally block]
  F --> G[Exception propagates]
  C --> H[Run finally block]
  E --> H
  H --> I[Continue after try]
```

When a line in `try` fails, the **rest of the `try` block is skipped**. Python does not come back to it.

::: {.example title="Three calls, three paths"}
```python
# share_bill.py - every path through a try statement
def share(bill, people):
    print("Share among", people)
    try:
        each = bill / int(people)
        print("  try: finished")
    except ValueError as e:
        print("  except:", e)
    else:
        print(f"  else: Rs {each:.2f} each")
    finally:
        print("  finally: always")

share(900, "4")
share(900, "four")
share(900, "0")
print("End of program")
```

```text
Share among 4
  try: finished
  else: Rs 225.00 each
  finally: always
Share among four
  except: invalid literal for int() with base 10: 'four'
  finally: always
Share among 0
  finally: always
Traceback (most recent call last):
  File "share_bill.py", line 16, in <module>
    share(900, "0")
  File "share_bill.py", line 5, in share
    each = bill / int(people)
           ~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

1. **`"4"`:** no exception, so `try`, `else`, `finally`.
2. **`"four"`:** `int()` raises a ValueError. The rest of `try` and the `else` are skipped.
3. **`"0"`:** a ZeroDivisionError does not match `except ValueError`. `finally` still runs, then the exception propagates and the program stops. `End of program` is never printed.
:::

Why use `else`? Keep in `try` only the line that may fail. Code in `else` is not protected by the handlers above it, so a mistake there is not hidden.

::: {.interactive file="try-except-flow.html"}
In `share_bill.py`, change `except ValueError as e:` to `except Exception as e:`. Predict which blocks run for `share(900, "0")` now, and whether `End of program` is printed. Then change the line on the page and follow the third call.
:::

### Asking again until the input is good

```python
# ask_marks.py - repeat until the user types a whole number
while True:
    try:
        marks = int(input("Marks: "))
    except ValueError:
        print("Please type a whole number.")
    else:
        break
print("Saved:", marks)
```

```text
Marks: abc
Please type a whole number.
Marks: 78
Saved: 78
```

A bad value runs the `except` block and the loop repeats. A good value runs `else`, and `break` leaves the loop.

::: try
Write `speed.py` with a function `speed(km, hours)`. It prints the speed, or `Time cannot be zero` for a ZeroDivisionError, and always prints `Checked`. Call it with `(150, 5)` and `(80, 0)`. Step 1: inside the function write `try:` and `result = km / hours`. Step 2: add `except ZeroDivisionError:`. Now add `else` and `finally`.
:::

::: misconception
"After the `except` block, Python returns to the line that failed." It never does. The program continues after the whole `try` statement. To try again, put the `try` inside a loop.
:::

::: keyidea
`try` holds the risky code, `except` handles a matching exception, `else` runs on success, and `finally` runs always.
:::

::: check
1. In `share_bill.py`, which blocks run for `share(900, "-3")`?
2. Why is `break` in `ask_marks.py` placed in `else`, and what goes wrong if it is in `finally`?
3. A `try` block has three lines and the second one raises a handled exception. Does the third line run?
:::

## 3.3 Handling Multiple Exceptions
A canteen order can fail because the item is not on the menu, or because the quantity is not a number. Each problem needs its own message. How do you handle both?

::: definition
A `try` statement may have **several `except` clauses**. Python checks them from top to bottom and runs only the **first** one that matches.

A clause **matches** if the exception belongs to the named class or to one of its subclasses.

The **tuple form**, `except (ValueError, KeyError):`, handles several exceptions with one block.
:::

::: {.example title="One order, different failures"}
```python
# canteen_order.py - separate clauses and the tuple form
menu = {"momo": 180, "tea": 35}

def order(item, qty):
    try:
        print(f"{item}: Rs {menu[item] * int(qty)}")
    except KeyError:
        print(f"Sorry, no {item} today")
    except (ValueError, TypeError) as e:
        print(f"Bad quantity: {type(e).__name__}")

order("momo", "2")
order("pizza", "1")
order("tea", "two")
order("tea", None)
```

```text
momo: Rs 360
Sorry, no pizza today
Bad quantity: ValueError
Bad quantity: TypeError
```

1. **Separate clauses** because the two problems need different messages.
2. **Tuple form** because a ValueError (`"two"`) and a TypeError (`None`) need the same message.
3. `type(e).__name__` gives the name of the exception's class as a string.
:::

The brackets matter. Up to Python 3.13, `except ValueError, TypeError:` is a SyntaxError. Python 3.14 and newer allow it when there is no `as`, but always write the brackets: they work in every version.

### Order: most specific first
Exceptions form a family tree (Unit 2), so a clause for a parent class also catches its children.

```mermaid
%% caption: Figure 3.3 — Part of the exception family tree
flowchart TD
  B[BaseException] --> E[Exception]
  B --> K[KeyboardInterrupt]
  E --> A[ArithmeticError] --> Z[ZeroDivisionError]
  E --> L[LookupError]
  L --> I[IndexError]
  L --> Y[KeyError]
  E --> V[ValueError] --> U[UnicodeError] --> D[UnicodeDecodeError]
  E --> T[TypeError]
  E --> O[OSError] --> F[FileNotFoundError]
```

```python
# wrong_order.py - the general clause hides the specific one
try:
    print(10 / 0)
except Exception:
    print("Something went wrong")
except ZeroDivisionError:
    print("Cannot divide by zero")
```

```text
Something went wrong
```

`ZeroDivisionError` is a descendant (a child, or a child of a child) of `Exception`, so the first clause matches and the second can never run. Python gives no warning. Put the **child before the parent**.

| Form | Catches | Use it |
|---|---|---|
| `except ValueError:` | one class and its subclasses | normally |
| `except (A, B):` | any class in the tuple | same response for several |
| `except Exception as e:` | nearly every error | last clause, and show `e` |
| `except:` (bare) | everything, even Ctrl+C | avoid |

Ctrl+C raises `KeyboardInterrupt`, which is outside `Exception`. A bare `except:` catches it too, so the user may be unable to stop the program.

::: try
Write `pick.py` with a function `pick(text)` that prints `100 / nums[int(text)]` for `nums = [5, 0, 20]`. Handle a ValueError and an IndexError together with `Choose 0, 1 or 2`, and a ZeroDivisionError with `That number is zero`. Test `"0"`, `"1"`, `"7"` and `"x"`. Step 1: `try:` and the `print`. Step 2: the tuple clause. Finish it.
:::

::: misconception
"`except Exception: pass` makes my program safe." It makes your program silent. Even a misspelt variable name (a NameError) disappears, and you cannot find the bug. Name the exceptions you expect.
:::

::: keyidea
Only the first matching `except` clause runs, so write the most specific exceptions first and the general ones last.
:::

::: check
1. A student writes `except LookupError:` and then `except KeyError:`. What is wrong?
2. When would you choose the tuple form instead of two clauses?
3. In `canteen_order.py`, what is printed for `order("pizza", "two")`, and why only one message?
:::

## 3.4 Writing your own Exception
Python knows that `10 / 0` is wrong. It does not know that selling 5 samosas when only 3 are left is wrong. That is *your* rule. Unit 2 (topic 2.7) showed how to raise an error for such a rule; now you will use the error to *repair* the problem.

### The raise statement

::: definition
**`raise SomeError("message")`** creates an exception object and raises it at once. The function stops there, and the exception propagates to the caller.

A **custom exception** (user-defined exception) is a class you write that inherits from `Exception`, usually with a name ending in `Error`.
:::

```python
>>> def set_marks(m):
...     if not 0 <= m <= 100:
...         raise ValueError(f"marks must be 0 to 100, not {m}")
...     return m
...
>>> set_marks(78)
78
>>> set_marks(120)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 3, in set_marks
ValueError: marks must be 0 to 100, not 120
```

Use a built-in exception when one fits, such as ValueError for a bad value. Write your own when callers need to recognise *your* problem, or need data about it.

### A custom exception with data
In Unit 2 (topic 2.7), `LowBalance` stored how much money was short, and the handler printed it. Here we use the same idea inside a class and go two steps further: the handler uses the data to **try again**, and a refused action leaves the object unchanged.

::: {.example title="Selling what is left"}
```python
# stock_sale.py - the handler uses the data to try again
class OutOfStockError(Exception):
    """Raised when a customer asks for more than the stock."""
    def __init__(self, item, left):
        super().__init__(f"only {left} {item} left")
        self.left = left

class Canteen:
    def __init__(self, stock):
        self.stock = stock

    def sell(self, item, qty):
        if qty <= 0:
            raise ValueError("quantity must be above 0")
        if qty > self.stock[item]:
            raise OutOfStockError(item, self.stock[item])
        self.stock[item] -= qty
        print("Sold", qty, item)

canteen = Canteen({"samosa": 10})
for qty in [7, 5, -2]:
    try:
        canteen.sell("samosa", qty)
    except OutOfStockError as e:
        print("Sorry,", e)
        if e.left > 0:
            canteen.sell("samosa", e.left)
    except ValueError as e:
        print("Wrong order:", e)
print("Stock:", canteen.stock)
```

```text
Sold 7 samosa
Sorry, only 3 samosa left
Sold 3 samosa
Wrong order: quantity must be above 0
Stock: {'samosa': 0}
```

1. **Inherit from `Exception`** and pass the message to `super().__init__()`, as in Unit 2.
2. **`self.left`** is data. The handler needs the *number* 3 to sell again; it should not have to cut it out of the message.
3. **Check before you change.** `raise` leaves `sell()` before the subtraction, so the refused order of 5 does not touch the stock.
4. **Guard the second try.** If nothing is left, `sell("samosa", 0)` would raise a new ValueError inside the handler, and the clauses of the same `try` do not catch it. The `if` prevents this.
:::

```mermaid
%% caption: Figure 3.4 — sell() either returns or raises
sequenceDiagram
  participant M as Main program
  participant C as canteen.sell()
  M->>C: sell(item, qty)
  alt qty is 0 or less
    C-->>M: raise ValueError
  else qty above stock
    C-->>M: raise OutOfStockError
    Note over M: if left > 0, sell that many
  else qty is fine
    C-->>M: return, stock reduced
  end
```

`sell()` only *detects* the problem. The caller decides what to do: try again, ask the user or stop.

### Raising again
Sometimes a handler wants to note an error but not solve it. `raise` alone inside an `except` block raises the same exception again:

```python
>>> try:
...     int("ten")
... except ValueError:
...     print("noted")
...     raise
...
noted
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ValueError: invalid literal for int() with base 10: 'ten'
```

::: try
A bus has 30 seats. Write `bus_seats.py` with a class `BusFullError(Exception)` that stores `extra`, the number of people without a seat, and a function `book(people)` that raises it when `people > 30`. Call `book(28)` and `book(34)` in a loop. Step 1: `class BusFullError(Exception):` with `__init__(self, people)`. Step 2: call `super().__init__("bus is full")` and set `self.extra = people - 30`. Finish it.
:::

::: misconception
"`raise` and `return` do the same job, because both leave the function." `return` hands a result to the caller. `raise` starts an error that stops the program unless a handler catches it.
:::

::: keyidea
Use `raise` to report a broken rule; inherit from `Exception` and store data in `__init__` so that the handler can act on it.
:::

::: check
1. Why is `print("Wrong"); return None` inside `sell()` worse than raising an exception?
2. What would `print("Sorry,", e)` lose if `super().__init__(...)` were called with no message? Would the second sale still work?
3. In `stock_sale.py`, how many samosas are in stock just after the order for 5 is refused? Explain.
:::

## 3.5 File handling Modes
One wrong letter in `open()` can erase a year of records. Which letter is safe for which job?

::: definition
The **mode** is the string given to `open()` that says what you will do with the file. It has one main letter (`r`, `w`, `a` or `x`) and, if needed, `+` (both read and write) and `b` (binary) or `t` (text, the default).
:::

You met the text modes in Python I, Unit 7. This is the full table; to **truncate** is to empty the file.

| Mode | Read | Write | If the file exists | If it is missing | Position at start |
|---|---|---|---|---|---|
| `r` | yes | no | opens it | FileNotFoundError | start |
| `w` | no | yes | truncates it | creates it | start |
| `a` | no | yes | keeps it | creates it | end |
| `x` | no | yes | FileExistsError | creates it | start |
| `r+` | yes | yes | keeps it | FileNotFoundError | start |
| `w+` | yes | yes | truncates it | creates it | start |
| `a+` | yes | yes | keeps it | creates it | end |
| `x+` | yes | yes | FileExistsError | creates it | start |

Add `b` to any of them for a binary file: `rb`, `wb`, `ab`, `xb`, `rb+` and so on.

```mermaid
%% caption: Figure 3.5 — Choosing a mode
flowchart TD
  A{Only reading?} -->|Yes| R[r]
  A -->|No| N{Must file be new?}
  N -->|Yes| X[x]
  N -->|No| B{Keep old contents?}
  B -->|No| W[w: replace all]
  B -->|Yes| C{Where to write?}
  C -->|At the end| P[a]
  C -->|In place| Q[r+]
```

### Mode x protects a file

```python
>>> with open("result.txt", "x", encoding="utf-8") as f:
...     f.write("Sita,78\n")
...
8
>>> open("result.txt", "x", encoding="utf-8")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
FileExistsError: [Errno 17] File exists: 'result.txt'
```

The first `open()` creates the file. The second refuses, so the old result is safe. With `"w"` it would be gone.

### Text mode and binary mode
A **binary mode** gives you the exact bytes of a file as a `bytes` object, written `b"..."`. Text mode does two extra jobs: it turns bytes into characters with an encoding, and it translates line endings. Windows ends a line with two characters, `\r\n`; Linux and macOS use `\n` (Python I, Unit 7). Here we write a Windows line ending byte for byte, then read it in both ways:

```python
>>> with open("win.txt", "wb") as f:
...     f.write(b"momo\r\n")
...
6
>>> with open("win.txt", "rb") as f:
...     f.read()
...
b'momo\r\n'
>>> with open("win.txt", "r", encoding="utf-8") as f:
...     f.read()
...
'momo\n'
```

Text mode gives a clean `\n` on every system. In the same way, writing `"\n"` in text mode on Windows stores `\r\n`. So use text mode for text. Use binary mode for pictures, PDFs and music, where changing even one byte would damage the file.

| Criterion | Text mode | Binary mode |
|---|---|---|
| You read and write | `str` | `bytes` |
| `encoding` | give `"utf-8"` | not allowed |
| Line endings | translated | untouched |
| Use for | `.txt`, `.csv`, `.py` | `.jpg`, `.pdf`, `.mp3` |

### Always write encoding="utf-8"
An **encoding** is the rule that turns characters into bytes and back; UTF-8 can store every language. Before Python 3.15, Windows used an older default, usually cp1252, which has no Nepali letters. Then writing `नेपाल` stops with a UnicodeEncodeError. Reading a UTF-8 file with the wrong encoding gives nonsense or a UnicodeDecodeError:

```python
>>> with open("nepal.txt", "w", encoding="utf-8") as f:
...     f.write("नेपाल")
...
5
>>> with open("nepal.txt", encoding="utf-8") as f:
...     f.read()
...
'नेपाल'
>>> with open("nepal.txt", encoding="cp1252") as f:
...     f.read()[:6]
...
'à¤¨à¥‡'
```

Each Devanagari character takes 3 bytes, and cp1252 tries to read every byte as a separate letter. A few bytes have no letter in cp1252, so some Nepali words, such as विद्या, give a UnicodeDecodeError instead. Python 3.15 uses UTF-8 by default everywhere, but older versions are still common, so always write it.

::: try
Choose a mode and give a reason: (a) add today's visitors to `visitors.txt`; (b) copy `photo.jpg`; (c) create `config.txt` only if it does not exist. (a) is done for you: `a`, because old lines must stay and new ones go at the end. Do (b) and (c).
:::

::: misconception
"`r+` and `w+` are the same, because both read and write." `w+` empties the file as soon as it opens. `r+` keeps the contents, but needs an existing file.
:::

::: keyidea
Choose the mode by what must happen to the old contents: `r` reads them, `a` keeps them, `w` destroys them, `x` refuses to touch them.
:::

::: check
1. A student opens `marks.txt` with `"w"` and then calls `f.read()` to see the marks. Name two things that go wrong.
2. Why is it an error to give `encoding="utf-8"` with mode `"rb"`?
3. Which mode lets you change the first line of an existing file without emptying it?
:::

## 3.6 Reading Files
A sales file has a million lines. Must all of them be in memory to add up one column?

::: definition
**Reading line by line** means looping over the file object, `for line in f:`. Python gives one line at a time, each as a string that ends in `\n` (the last line may have none).
:::

| Tool (Python I, Unit 7) | Gives | Memory |
|---|---|---|
| `f.read()` | the rest of the file as one string | whole file |
| `f.readline()` | the next line; `""` at the end | one line |
| `f.readlines()` | a list of the remaining lines | whole file |
| `for line in f:` | each line in turn | one line |

The `for` loop works because a file object is an iterator (Unit 2). It is the best choice for most text files.

### Handling bad lines
Now solve the result-day problem: skip blank lines, report bad ones and use the rest.

The file `sales.txt` contains:

```text
momo,1800
tea,absent

thukpa,1200
samosa
```

```mermaid
%% caption: Figure 3.6 — What happens to each line of sales.txt
flowchart TD
  A{Another line?} -->|No| Z[Print total]
  A -->|Yes| B[strip the line]
  B --> C{Empty?}
  C -->|Yes| A
  C -->|No| D[split and int]
  D --> E{ValueError?}
  E -->|Yes| F[Report line number] --> A
  E -->|No| G[Add to total] --> A
```

::: {.example title="A report that survives bad lines"}
```python
# sales_report.py - skip blanks, report bad lines, total the rest
total = 0
with open("sales.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        line = line.strip()
        if line == "":
            continue
        try:
            item, amount = line.split(",")
            amount = int(amount)
        except ValueError:
            print(f"Line {number} skipped: {line}")
        else:
            total += amount
print("Total: Rs", total)
```

```text
Line 2 skipped: tea,absent
Line 5 skipped: samosa
Total: Rs 3000
```

1. **`enumerate(f, start=1)`** gives each line with its number (Unit 1).
2. **`strip()`** removes the `\n`; a blank line becomes `""` and is skipped.
3. **The `try` is inside the loop**, so one bad line does not end the loop.
4. **Two problems, one exception:** `int("absent")` raises a ValueError, and so does unpacking one value into two names (`samosa`).
5. **Check:** 1800 + 1200 = 3000.
:::

::: try
Write `longest.py` that prints the longest line of `sales.txt` and its length, without the `\n`. Step 1: `longest = ""`. Step 2: loop over the file and strip each line. Write the `if` and the final `print`.
:::

::: misconception
"I can loop over the same open file twice." After the first loop the position is at the end, so a second loop gets no lines. Call `f.seek(0)` first (Python I, Unit 7), or open the file again.
:::

::: keyidea
Read text files with `for line in f:`, strip each line, and put the `try` inside the loop so that one bad line cannot stop the rest.
:::

::: check
1. Suppose the whole loop of `sales_report.py`, including `total += amount`, were inside one `try`, with the same `except` after the loop. What would be printed?
2. Why does `print(line)` without `strip()` leave blank lines between the lines?
3. Which tool would you use for a 5 GB log file, and why?
:::

## 3.7 Writing & Appending to Files
Sita has paid her fee, so one line of the dues file must change. Can you change just one line inside a text file?

::: definition
**Writing** (`"w"`) replaces the whole file. **Appending** (`"a"`) adds new data after the old.

To **update** a text file is to read all of it, change the data in memory, and write all of it back.
:::

`f.write(s)` writes one string, adds no `\n`, and returns the number of characters. `f.writelines(list)` writes many strings, also without `\n`. `print(..., file=f)` adds the `\n` for you.

::: {.example title="Keeping a dues file"}
**Step 1: append.** Each call adds one record:

```python
# dues_add.py - append records to dues.txt
def add_due(name, amount):
    with open("dues.txt", "a", encoding="utf-8") as f:
        f.write(f"{name},{amount}\n")

add_due("सीता", 1500)
add_due("Ram", 800)
add_due("Hari", 2200)
```

Now `dues.txt` contains:

```text
सीता,1500
Ram,800
Hari,2200
```

**Step 2: update.** Ram pays Rs 500:

```python
# dues_pay.py - read all, change one record, write all
dues = {}
with open("dues.txt", encoding="utf-8") as f:
    for line in f:
        name, amount = line.strip().split(",")
        dues[name] = int(amount)

dues["Ram"] -= 500

with open("dues.txt", "w", encoding="utf-8") as f:
    for name, amount in dues.items():
        print(name, amount, sep=",", file=f)
print("Updated", len(dues), "records")
```

```text
Updated 3 records
```

Now `dues.txt` contains:

```text
सीता,1500
Ram,300
Hari,2200
```

1. **Read first, then open with `"w"`.** The other order would empty the file before you read it.
2. **Why not change one line in place?** Lines sit side by side on the disk. A shorter or longer line would leave old characters behind or overwrite the next line.
:::

```mermaid
%% caption: Figure 3.7 — Updating a text file
flowchart LR
  A[dues.txt] -->|read, mode r| B[Dictionary in memory]
  B -->|change Ram| C[New data]
  C -->|write, mode w| D[dues.txt replaced]
```

| Criterion | Write `w` | Append `a` |
|---|---|---|
| Old data | lost | kept |
| Run the program twice | same file | records added twice |
| Use for | reports, updates | logs, new records |

::: try
Write `log_visit.py` with a function `log(name)` that appends `name` to `visits.log`, one per line. Call it for `"Gita"` and `"Bikash"`, then read the file and print the number of lines. Step 1: open with `"a"`. What is printed on the first run and on the second?
:::

::: misconception
"Append mode starts a new line for me." It starts exactly after the last character. If the old last line has no `\n`, the new record is joined to it. End every record with `\n`.
:::

::: keyidea
Append new records with `"a"`; to change an old record, read everything, change it in memory and write everything back with `"w"`.
:::

::: check
1. What does `dues.txt` hold if you run `dues_add.py` a second time after `dues_pay.py`?
2. In `dues_pay.py`, what happens if the line `dues["Ram"] -= 500` uses a name that is not in the file? Is the file damaged?
3. Write one statement that saves `["a", "b"]` to an open file `f` as two lines.
:::

## 3.8 Handling File Exceptions
Your program works on your laptop. On the lab PC the file is in another folder, or open in Excel, or not text at all. Files belong to the outside world, so even correct code can fail.

::: definition
**`OSError`** is the parent class of exceptions that come from the operating system, including most file problems. Its object stores `e.filename` (the file) and `e.strerror` (the reason in words).
:::

| Exception | When it happens | Parent |
|---|---|---|
| FileNotFoundError | reading a missing file, or a wrong folder | OSError |
| FileExistsError | mode `x` on an existing file | OSError |
| PermissionError | no right to use the file, or another program has locked it | OSError |
| IsADirectoryError | opening a folder (Windows gives PermissionError) | OSError |
| UnicodeDecodeError | the bytes do not fit the encoding | ValueError (through UnicodeError) |

Note the last row: an undecodable file is **not** an OSError.

```python
>>> try:
...     open("mark.txt", encoding="utf-8")
... except OSError as e:
...     print(type(e).__name__, "|", e.filename, "|", e.strerror)
...
FileNotFoundError | mark.txt | No such file or directory
```

::: {.example title="A loader for any file"}
First make three test files:

```python
# make_tests.py - one good file and two bad ones
with open("good.txt", "w", encoding="utf-8") as f:
    f.write("78\n92\n")
with open("word.txt", "w", encoding="utf-8") as f:
    f.write("78\nabsent")
with open("photo.jpg", "wb") as f:
    f.write(b"\xff\xd8\xff")      # how a real JPEG picture starts
```

```python
# load_marks.py - a clear message for each file problem
def load_marks(filename):
    """Return a list of marks, or an empty list if loading fails."""
    try:
        with open(filename, encoding="utf-8") as f:
            marks = [int(line) for line in f]
    except FileNotFoundError:
        print(f"{filename}: not found, check the name and folder")
    except OSError as e:
        print(f"{filename}: cannot open, {e.strerror}")
    except UnicodeDecodeError:
        print(f"{filename}: not a UTF-8 text file")
    except ValueError as e:
        print(f"{filename}: {e}")
    else:
        return marks
    return []

for name in ["good.txt", "mark.txt", "photo.jpg", "word.txt"]:
    print(load_marks(name))
```

```text
[78, 92]
mark.txt: not found, check the name and folder
[]
photo.jpg: not a UTF-8 text file
[]
word.txt: invalid literal for int() with base 10: 'absent'
[]
```

1. **Child before parent, twice:** FileNotFoundError before OSError, and UnicodeDecodeError before ValueError.
2. **`else` returns the marks** only when everything worked.
3. `OSError` also covers a locked file or a folder.
:::

```mermaid
%% caption: Figure 3.8 — Which clause of load_marks() runs
flowchart TD
  A[open and read] --> B{Exception?}
  B -->|none| C[else: return marks]
  B -->|file missing| D[FileNotFoundError]
  B -->|other system problem| E[OSError]
  B -->|not UTF-8| F[UnicodeDecodeError]
  B -->|not a number| G[ValueError]
  D --> H[Return empty list]
  E --> H
  F --> H
  G --> H
```

::: try
Write `new_report.py` with a function `create(filename)` that creates a file with mode `"x"`, writes `Report\n` and prints `Created`. If the file exists, print `Already there, not changed`; for any other OSError print its reason. Call it twice with `"report.txt"`. Step 1: `try:` and `with open(filename, "x", encoding="utf-8") as f:`. Finish it.
:::

::: misconception
"If I check that the file exists first, I do not need `try`." The file can be deleted or locked between the check and the `open()`, and it may still be unreadable. Open it and handle the exception.
:::

::: keyidea
Most file problems are OSErrors, so handle the specific ones you can explain first, then `OSError` for the rest.
:::

::: check
1. Why would the UnicodeDecodeError clause never run if `except ValueError` came before it?
2. A user has `marks.csv` open in Excel and your program cannot write to it. Which exception would you expect? Would `except OSError` catch it?
3. Why does `load_marks()` not use `except Exception`?
:::

## 3.9 The with statement
You open a file, and an exception strikes before `f.close()`. The file stays open, your last lines may not be saved, and Windows may refuse to delete it. How can you be sure it closes?

::: definition
The **`with` statement** runs a block with a resource, such as an open file, and always cleans up when the block ends.

A **context manager** is an object that works with `with`. It has two special methods: `__enter__()` runs at the start and gives the value after `as`; `__exit__()` runs at the end, error or not. A file object is a context manager whose `__exit__()` closes the file.
:::

You have used `with` since Python I. It is a short form of `try`/`finally`:

```python
# two_ways.py - the long way and the short way
f = open("note.txt", "w", encoding="utf-8")
try:
    f.write("Lab on Sunday\n")
finally:
    f.close()

with open("note.txt", "a", encoding="utf-8") as g:
    g.write("Bring your ID card\n")
print(f.closed, g.closed)
```

```text
True True
```

### Closed even after an error

::: {.example title="An error inside the with block"}
```python
# with_error.py - the file closes, and the exception goes on
try:
    with open("bill.txt", "w", encoding="utf-8") as f:
        f.write("momo,180\n")
        f.write(35)
except TypeError as e:
    print("Error:", e)
print("Closed?", f.closed)
with open("bill.txt", encoding="utf-8") as f:
    print("Saved:", f.read(), end="")
```

```text
Error: write() argument must be str, not int
Closed? True
Saved: momo,180
```

1. The second `write()` raises a TypeError, so the block ends early.
2. `with` closes the file first, which saves the first line to the disk.
3. The exception then propagates to the `except` **outside** the `with`.
:::

```mermaid
%% caption: Figure 3.9 — What with does
flowchart TD
  A[__enter__ runs] --> B[Run the block]
  B --> C{Exception?}
  C -->|No| D[__exit__ closes file]
  C -->|Yes| E[__exit__ closes file]
  D --> F[Continue after with]
  E --> G[Exception propagates]
```

### Your own context manager
Any class with the two methods works. `__exit__` receives three values about the exception, all `None` if there was none:

```python
# lab_door.py - see when __enter__ and __exit__ run
class LabDoor:
    def __enter__(self):
        print("Unlock the lab")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("Lock the lab, error:", exc)

with LabDoor():
    print("Class in progress")
try:
    with LabDoor():
        int("ten")
except ValueError:
    print("Handled outside")
```

```text
Unlock the lab
Class in progress
Lock the lab, error: None
Unlock the lab
Lock the lab, error: invalid literal for int() with base 10: 'ten'
Handled outside
```

Our `__exit__` returns nothing, so the exception continues. If `__exit__` returns True, the exception is stopped there; a file object never does this.

One `with` can open two files (Python I, Unit 7): `with open(a, encoding="utf-8") as src, open(b, "w", encoding="utf-8") as dst:`. Both are closed at the end.

::: try
Write `copy_upper.py` that copies `note.txt` to `note_big.txt` in capital letters, using one `with` for both files. Then print the new file. Step 1: write the `with` line as above. Step 2: loop over `src` and write `line.upper()` to `dst`.
:::

::: misconception
"`with open(...)` handles the exception, so I do not need `try`." It only cleans up. The exception continues, and without an `except` the program still stops.
:::

::: keyidea
`with` guarantees cleanup, `try`/`except` handles the error; a reliable file program uses both.
:::

::: check
1. Which part of a `try` statement does `with` replace?
2. In `with_error.py`, why is `momo,180` in the file although the program met an error?
3. What happens if the file in `with open("none.txt") as f:` does not exist? Is there anything to close?
:::

## Connections
Unit 2 gave you classes and inheritance; here they explained why one `except` can catch a whole family, and how to build your own exception. Unit 1's `strip()`, `split()` and loops did the work on each line. Exceptions return in later units: database errors in Unit 6 and lost connections in Unit 7.

In industry, every serious program handles exceptions at its edges, where it meets users, files and networks, and records them in log files.

## Summary
- Syntax errors appear before the program runs, exceptions while it runs; logic errors give no message.
- An unhandled exception propagates from function to caller and finally stops the program with a traceback.
- `else` runs only if `try` had no exception; `finally` runs always.
- Only the first matching `except` runs, and a parent class catches its children: write specific clauses first.
- `raise` reports a broken rule; a custom exception inherits from `Exception` and can carry data.
- `r` reads, `w` truncates, `a` appends, `x` creates only a new file; `+` adds the other direction, `b` gives bytes.
- Always give `encoding="utf-8"` for text; text mode translates `\r\n` to `\n`.
- Loop over the file to read it; to update a text file, read all, change, write all.
- Most file problems are OSErrors, but UnicodeDecodeError is a ValueError.
- `with` always closes the file but does not handle the exception.

## Key terms
| Term | Meaning |
|---|---|
| Syntax error | a break in Python's grammar, found before running |
| Exception | an error that happens while the program runs |
| Logic error | a mistake that gives a wrong answer without a message |
| Propagate | to pass from a function to its caller until handled |
| Exception handling | responding to an exception so the program continues or ends cleanly |
| Handler | an `except` block |
| Cleanup | work that must always be done, such as closing a file |
| Tuple form | `except (A, B):`, one block for several exceptions |
| `raise` | the statement that starts an exception |
| Custom exception | your own class that inherits from `Exception` |
| Mode | the string that tells `open()` what you will do |
| Truncate | to empty a file |
| Binary mode | reading or writing exact bytes (`b`) |
| Encoding | the rule that turns characters into bytes and back |
| Update | read all, change in memory, write all back |
| OSError | parent class of most file exceptions |
| Context manager | an object with `__enter__` and `__exit__`, used by `with` |

## Practice questions

### Short answer
**Q1.** Differentiate between a syntax error and an exception. *[2 marks · Understand]*

**Q2.** When do the `else` and `finally` blocks of a `try` statement run? *[2 marks · Remember]*

**Q3.** Write an `except` clause that handles ValueError and ZeroDivisionError together and prints the message. *[2 marks · Apply]*

**Q4.** Differentiate between modes `"w"` and `"x"`. *[2 marks · Understand]*

**Q5.** Why should `encoding="utf-8"` be given when Nepali text is written on Windows? *[2 marks · Understand]*

**Q6.** What is the output of this program? Explain. *[2 marks · Analyse]*

```python
# quiz.py - which clause runs?
try:
    print(int("7") / 0)
except ArithmeticError:
    print("A")
except ZeroDivisionError:
    print("Z")
```

### Medium answer
**Q7.** Explain the `try` statement with all four parts. Use an example and say which blocks run in each case. *[5 marks · Understand]*

**Q8.** A password must have at least 8 characters and at least one capital letter. Create an exception `PasswordError` that stores a list of **all** the broken rules. Write a function `check(password)` that raises it, and a handler that prints each broken rule on its own line. *[5 marks · Create]* *(links Unit 2)*

**Q9.** Explain the file modes `r`, `w`, `a`, `x` and `r+`, and the difference between text and binary mode. *[5 marks · Understand]*

**Q10.** Each line of `marks.csv` is `name,marks`, but names may have extra spaces and odd capitals, such as `  ram THAPA ,78`. Write a program that prints each name in title case with its marks, and skips lines whose marks are not numbers. *[5 marks · Apply]* *(links Unit 1)*

### Long answer
**Q11.** Explain exception handling in Python: kinds of errors, handling multiple exceptions and the order of `except` clauses, `raise`, and custom exceptions. Give a program that uses a custom exception with data. *[10 marks · Apply]*

**Q12.** Explain reading, writing, appending to and updating a text file. Write a program that stores three items with prices, raises every price by 10%, and handles file exceptions using `with`. *[10 marks · Apply]*

### Application
**Q13.** A junior wrote this program to add one student's marks to a class file. The teacher says the file never has any marks in it, and the program always prints `File error`. *[10 marks · Evaluate]*

```python
# roll_add.py - buggy version
name = input("Name: ")
marks = input("Marks: ")
try:
    f = open("class_marks.txt", "w")
    f.write(name + "," + int(marks))
    f.close()
except Exception:
    print("File error")
except ValueError:
    print("Marks must be a number")
```

(a) Find at least five problems and explain each. (b) Write a corrected program that also rejects marks outside 0 to 100 by raising an exception. Show sample runs for `सीता` with 85, `Ram` with `abc`, and `Hari` with 120. (c) Explain why your program cannot damage the old records.

## Answers

### Before you start
1. `['tea', '35']`. `strip()` removes the `\n`, and `split(",")` cuts at the comma. `'35'` is still a string.
2. `"w"`. Mode `"a"` keeps the contents and adds at the end.
3. Yes. An object of a subclass is also an object of its parent class. In this unit the same rule decides which `except` clause matches.

### 3.1 Errors
1. (a) Syntax error: the bracket is not closed. (b) Exception: a ValueError when the line runs. (c) Logic error: it runs, but the area should be `length * width`.
2. A KeyError.
3. The exception from `show_fee("Ram", 60000, 0)` is not handled, so the program stops at line 9. Later lines never run.

**Your turn:** none in this topic.

### 3.2 Exception handling with try
1. `try`, `else` and `finally`. `int("-3")` is a valid number, so no exception happens; `else` prints `Rs -300.00 each`. Python sees no error: this is a logic problem that your own check must catch.
2. `else` runs only when the conversion worked, so the loop ends only with good input. In `finally` it would run after bad input too: the loop would end after `abc`, and `print("Saved:", marks)` would raise a NameError because `marks` was never set.
3. No. The rest of the `try` block is skipped, and the program continues after the `try` statement.

**Your turn:**

```python
# speed.py - all four parts of try
def speed(km, hours):
    try:
        result = km / hours
    except ZeroDivisionError:
        print("Time cannot be zero")
    else:
        print(f"{result:.1f} km per hour")
    finally:
        print("Checked")

speed(150, 5)
speed(80, 0)
```

```text
30.0 km per hour
Checked
Time cannot be zero
Checked
```

### 3.3 Handling Multiple Exceptions
1. LookupError is the parent of KeyError, so the first clause catches every KeyError and the second never runs. Put `except KeyError:` first.
2. When the response is the same for all of them. Use separate clauses when each needs a different message or action.
3. `Sorry, no pizza today`. Python evaluates `menu[item]` first, and it raises a KeyError. The rest of the line, including `int("two")`, never runs, so there is only one exception.

**Your turn:**

```python
# pick.py - tuple form and a separate clause
nums = [5, 0, 20]

def pick(text):
    try:
        print(100 / nums[int(text)])
    except (ValueError, IndexError):
        print("Choose 0, 1 or 2")
    except ZeroDivisionError:
        print("That number is zero")

for text in ["0", "1", "7", "x"]:
    pick(text)
```

```text
20.0
That number is zero
Choose 0, 1 or 2
Choose 0, 1 or 2
```

None of the three classes is a parent of another, so here the order of the clauses does not matter.

### 3.4 Writing your own Exception
1. The caller cannot tell success from failure unless it remembers to test the result, so it may continue as if the sale worked. An exception cannot be ignored by accident, and the caller decides what to do about it.
2. The message: it would print only `Sorry,` with nothing after it. The second sale would still work, because it uses `e.left`, not the message.
3. Three. The first sale took 7 of the 10. The order for 5 raised an exception before the subtraction, so the stock did not change.

**Your turn:**

```python
# bus_seats.py - a custom exception that stores the extra people
class BusFullError(Exception):
    def __init__(self, people):
        super().__init__("bus is full")
        self.extra = people - 30

def book(people):
    if people > 30:
        raise BusFullError(people)
    print("Booked", people)

for people in [28, 34]:
    try:
        book(people)
    except BusFullError as e:
        print("Sorry,", e, "- without a seat:", e.extra)
```

```text
Booked 28
Sorry, bus is full - without a seat: 4
```

### 3.5 File handling Modes
1. `"w"` empties the file at once, so the marks are lost. It also does not allow reading, so `f.read()` raises an error (`io.UnsupportedOperation: not readable`).
2. Binary mode gives the raw bytes and never turns them into characters, so there is nothing for an encoding to do. Python raises a ValueError.
3. `r+`. It keeps the contents and starts at the beginning. The new text must have the same length in bytes as the old, or the rest of the file is spoiled.

**Your turn:** (b) `rb` to read the photo and `wb` to write the copy, because a picture must be copied byte for byte. (c) `x`, because it creates a new file but raises a FileExistsError instead of touching an old one.

### 3.6 Reading Files
1. `Line 2 skipped: tea,absent`, then `Total: Rs 1800`. The bad line 2 jumps out of the loop to the `except`, so lines 3 to 5 are never read and only momo is counted.
2. Each line already ends in `\n`, and `print()` adds another.
3. `for line in f:`. It keeps only one line in memory at a time; `read()` and `readlines()` would try to load all 5 GB.

**Your turn:**

```python
# longest.py - the longest line of a file
longest = ""
with open("sales.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if len(line) > len(longest):
            longest = line
print(longest, len(longest))
```

```text
thukpa,1200 11
```

### 3.7 Writing & Appending to Files
1. Six lines: the three updated records, then `सीता,1500`, `Ram,800` and `Hari,2200` again. Append mode never checks for duplicates.
2. `dues[...] -= 500` raises a KeyError and the program stops. The file is not damaged, because it has not yet been opened with `"w"`.
3. `f.writelines(["a\n", "b\n"])`, or `f.write("a\nb\n")`.

**Your turn:**

```python
# log_visit.py - append names, then count the lines
def log(name):
    with open("visits.log", "a", encoding="utf-8") as f:
        f.write(name + "\n")

log("Gita")
log("Bikash")
count = 0
with open("visits.log", encoding="utf-8") as f:
    for line in f:
        count += 1
print("Lines:", count)
```

```text
Lines: 2
```

The second run prints `Lines: 4`, because append mode keeps the first two lines.

### 3.8 Handling File Exceptions
1. UnicodeDecodeError is a descendant of ValueError, so `except ValueError` would match first and print a confusing message about bytes.
2. PermissionError, because Excel has locked the file. Yes: PermissionError is a child of OSError, so `except OSError` catches it.
3. It would also hide programming mistakes, such as a misspelt name (NameError), and the user would get a wrong message about the file. Naming the expected exceptions keeps real bugs visible.

**Your turn:**

```python
# new_report.py - create a file only once
def create(filename):
    try:
        with open(filename, "x", encoding="utf-8") as f:
            f.write("Report\n")
    except FileExistsError:
        print("Already there, not changed")
    except OSError as e:
        print("Cannot create:", e.strerror)
    else:
        print("Created")

create("report.txt")
create("report.txt")
```

```text
Created
Already there, not changed
```

### 3.9 The with statement
1. The `finally` block that closes the file. It does not replace `except`.
2. The first `write()` succeeded before the error. `with` then closed the file, which sent the waiting text to the disk.
3. `open()` raises a FileNotFoundError before the block starts. No file was opened, so there is nothing to close. Put the `with` inside a `try` to handle it.

**Your turn:**

```python
# copy_upper.py - one with statement, two files
with open("note.txt", encoding="utf-8") as src, open("note_big.txt", "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line.upper())
with open("note_big.txt", encoding="utf-8") as f:
    print(f.read(), end="")
```

```text
LAB ON SUNDAY
BRING YOUR ID CARD
```

### Practice questions
**Q1.** A syntax error breaks Python's grammar, for example a missing colon; it is found before the program starts, so no line runs. An exception happens while the program runs, for example `10 / 0` raises a ZeroDivisionError; the lines before it have already run, and it can be handled with `try`/`except`.

**Q2.** `else` runs only when the `try` block finishes without an exception. `finally` runs always: after success, after a handled exception, and before an unhandled exception propagates. It is used for cleanup such as closing a file.

**Q3.** The two classes go in a tuple, and `as e` gives the exception object:

```python
try:
    print(10 / int("0"))
except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)
```

```text
Error: division by zero
```

**Q4.** Both open a file for writing and create it if it is missing. If the file exists, `"w"` empties it and the old data is lost, while `"x"` raises a FileExistsError and leaves the file unchanged. Use `"x"` when old data must never be overwritten.

**Q5.** Before Python 3.15, Windows normally uses an older default encoding such as cp1252, which has no Devanagari letters, so writing Nepali text raises a UnicodeEncodeError. UTF-8 can store every language. Giving it when writing and reading makes the program work the same on every computer.

**Q6.** The output is `A`. `7 / 0` raises a ZeroDivisionError. Python checks the clauses from the top, and ArithmeticError is the parent of ZeroDivisionError, so the first clause matches. The second can never run; the child class should come first.

**Q7.** Marking points: purpose of each of the four parts (2 marks; ½ each); correct order and syntax (½ mark); working example (1 mark); blocks that run for success, handled and unhandled exception (1½ marks).

Model answer: Exception handling lets a program respond to an error instead of stopping. The `try` block holds the code that may fail. If an exception happens, the rest of the block is skipped and Python looks for a matching `except` clause. That block is the handler; with `as e` it can use the exception object and its message. The `else` block runs only if the `try` block had no exception, so it holds the work that depends on success. The `finally` block runs in every case and is used for cleanup, such as closing a file. The parts must be written in this order.

```python
# fare.py - the four parts of try
def fare(total, people):
    try:
        each = total / int(people)
    except ValueError:
        print("Type a number")
    else:
        print("Each pays Rs", each)
    finally:
        print("Done")

fare(600, "3")
fare(600, "three")
```

```text
Each pays Rs 200.0
Done
Type a number
Done
```

For `"3"`, the conversion and division work, so `try`, `else` and `finally` run. For `"three"`, `int()` raises a ValueError, so the `except` and `finally` blocks run and `else` is skipped. For `"0"`, a ZeroDivisionError happens, which no clause matches. `finally` still runs and prints `Done`; then the exception propagates to the caller, and the program stops with a traceback unless a handler is found there. After a handled exception, the program continues after the whole `try` statement, never at the failed line.

**Q8.** Marking points: class inherits from `Exception` (1 mark); `__init__` calls `super().__init__()` and stores the list (1 mark); function collects all broken rules before `raise` (1 mark); handler loops over the stored list (1 mark); output and explanation (1 mark).

```python
# password_check.py - one exception that carries a list
class PasswordError(Exception):
    """Raised when a password breaks one or more rules."""
    def __init__(self, problems):
        super().__init__(f"{len(problems)} rule(s) broken")
        self.problems = problems

def check(password):
    problems = []
    if len(password) < 8:
        problems.append("use at least 8 characters")
    if password == password.lower():
        problems.append("use a capital letter")
    if problems:
        raise PasswordError(problems)
    print("Password accepted")

for password in ["Pokhara2026", "momo"]:
    try:
        check(password)
    except PasswordError as e:
        print("Refused:", e)
        for problem in e.problems:
            print("-", problem)
```

```text
Password accepted
Refused: 2 rule(s) broken
- use at least 8 characters
- use a capital letter
```

Model answer: `PasswordError` inherits from `Exception`, so it can be raised and caught like a built-in exception. Its `__init__` passes a short message to the parent with `super().__init__()`, which is what `print(e)` shows, and stores the list in `self.problems`. `check()` tests every rule and collects the broken ones in a list. A password equal to its own lower-case copy has no capital letter. An empty list counts as false, so `raise` runs only if at least one rule is broken. It stops the function, so `Password accepted` is not printed. If we raised at the first broken rule, the user would correct one problem only to meet the next. The handler loops over `e.problems` and prints each one, which would be difficult if the exception held only a message. Because the clause names only `PasswordError`, other errors are not hidden.

**Q9.** Marking points: five modes, each with its effect on an existing and a missing file (2½ marks; ½ each); text mode (1 mark); binary mode (1 mark); example (½ mark).

Model answer: The mode is the second argument of `open()` and says how the file will be used.

| Mode | Use | File exists | File missing |
|---|---|---|---|
| `r` | read | opened at the start | FileNotFoundError |
| `w` | write | emptied | created |
| `a` | append | kept, writes go to the end | created |
| `x` | create and write | FileExistsError | created |
| `r+` | read and write | kept, starts at the beginning | FileNotFoundError |

`r` is the default. `w` is dangerous because the old data is lost as soon as the file opens. `a` suits logs, where new records are added. `x` protects an existing file. `r+` can read and overwrite without emptying.

A file is opened in text mode unless the mode has a `b`. In text mode we read and write strings. Python uses an encoding, which should be given as `encoding="utf-8"`, to turn characters into bytes and back, and it translates line endings: on Windows `\n` is stored as `\r\n` and becomes `\n` again when read. In binary mode, such as `rb` or `wb`, we read and write `bytes` objects. Nothing is translated and no encoding is allowed. Text mode suits `.txt` and `.csv` files. Binary mode suits pictures, music and PDFs, because changing any byte would damage them. For example, `open("photo.jpg", "rb")` reads a picture, and `open("log.txt", "a", encoding="utf-8")` adds to a log.

**Q10.** Marking points: opens with `with` and UTF-8 (1 mark); loops and splits each line (1 mark); cleans the name (1 mark); `try`/`except ValueError` inside the loop (1 mark); output (1 mark).

The file `marks.csv` contains:

```text
  ram THAPA ,78
sita rai,absent
HARI  lama,64
```

```python
# marks_csv_clean.py - clean names and skip bad marks
with open("marks.csv", encoding="utf-8") as f:
    for line in f:
        try:
            name, marks = line.split(",")
            marks = int(marks)
        except ValueError:
            print("Skipped:", line.strip())
        else:
            name = " ".join(name.split()).title()
            print(name, marks)
```

```text
Ram Thapa 78
Skipped: sita rai,absent
Hari Lama 64
```

`name.split()` removes every extra space and `" ".join()` puts one space back between the words; `title()` corrects the capitals. `int()` ignores the `\n` after the marks. The `try` is inside the loop, so a bad line is reported and the loop continues.

**Q11.** Marking points:

- Syntax errors, exceptions and logic errors with examples (2 marks).
- `try`/`except`, several clauses and the tuple form (2 marks).
- Order: first match wins, child before parent, with a reason (2 marks).
- `raise` and custom exception class inheriting from `Exception` (2 marks).
- Program with data in the exception, and its output (2 marks).

Model answer: Errors are of three kinds. A syntax error breaks the grammar, such as a missing colon, and is found before the program runs. An exception happens while the program runs, such as `int("ten")`, which raises a ValueError. A logic error gives a wrong answer without any message, such as an average without brackets. Only exceptions are handled with `try`.

An exception that is not handled propagates from the function to its caller, and finally stops the program with a traceback. To handle it, we put the risky code in a `try` block and write an `except` clause for each exception we expect. Several clauses give each problem its own response. If the response is the same, the tuple form `except (ValueError, TypeError) as e:` handles them together. An optional `else` runs when there was no exception, and `finally` runs always.

Python checks the clauses from top to bottom and runs only the first that matches. A clause matches its own class and all subclasses, because exceptions form a family tree. `except Exception:` therefore also catches a ZeroDivisionError. If it is written first, a later `except ZeroDivisionError:` can never run. So the most specific classes come first and the general ones last. A bare `except:` should be avoided, because it hides mistakes and even catches Ctrl+C.

Python cannot know the rules of our own problem, so we report them with `raise`, for example `raise ValueError("marks must be 0 to 100")`. `raise` stops the function at once and the caller handles the exception. When no built-in class fits, we write a custom exception: a class that inherits from `Exception`. Its `__init__` passes the message to `super().__init__()` and can store data for the handler.

```python
# library.py - a custom exception with data
class BookLimitError(Exception):
    def __init__(self, asked, limit):
        super().__init__(f"asked for {asked}, limit is {limit}")
        self.extra = asked - limit

def borrow(text):
    count = int(text)
    if count > 4:
        raise BookLimitError(count, 4)
    return count

for text in ["3", "6", "two"]:
    try:
        count = borrow(text)
    except BookLimitError as e:
        print("Refused:", e)
        print("Put back", e.extra)
    except ValueError:
        print("Not a number:", text)
    else:
        print("Borrowed", count)
```

```text
Borrowed 3
Refused: asked for 6, limit is 4
Put back 2
Not a number: two
```

For `"3"` the function returns and `else` runs. For `"6"` our rule is broken, so `borrow()` raises a BookLimitError; the handler prints the message and uses `e.extra`, which is 6 − 4 = 2. For `"two"`, `int()` raises a ValueError, and the second clause handles it. The program never crashes, and each problem gets a clear message.

**Q12.** Marking points:

- Reading: `for line in f`, `read()`, `readline()`, `readlines()`; strip and convert (2 marks).
- Writing with `w` and appending with `a`; no automatic `\n`; encoding (2 marks).
- Updating: read all, change, write all, with the reason (1 mark).
- `with` closes the file; file exceptions and OSError (2 marks).
- Working program and output (3 marks).

Model answer: A text file is opened with `open(name, mode, encoding="utf-8")`. To read, mode `r` is used. `read()` returns the whole file as one string, `readline()` the next line and `readlines()` a list of lines. The best way for most files is `for line in f:`, which keeps only one line in memory. Each line ends with `\n`, so we use `strip()`, then `split(",")` and `int()` or `float()` to get the values.

To write, mode `w` is used. It creates the file, or empties it if it exists. `write()` takes one string and adds no newline, so we add `\n` ourselves; `print(..., file=f)` adds it for us. Numbers must first be turned into text, for example with an f-string. Mode `a` appends: the old data is kept and everything new goes to the end. It suits logs and new records.

A line of a text file cannot safely be changed in place, because a new line of another length would overwrite the next line or leave old characters behind. So we read all the data into memory, change it, and write everything back with `w`. The file must be read before it is opened with `w`.

Files can fail for reasons outside the program. A missing file raises FileNotFoundError and a locked file PermissionError; both are children of OSError. The `with` statement closes the file when its block ends, even after an exception, so written data is saved. It does not handle the exception, so we place it inside a `try`.

```python
# price_rise.py - write, read, update, with exception handling
filename = "prices.txt"
items = {"momo": 180, "tea": 30, "thukpa": 200}
try:
    with open(filename, "w", encoding="utf-8") as f:
        for item, price in items.items():
            f.write(f"{item},{price}\n")

    new = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            item, price = line.strip().split(",")
            new[item] = int(price) * 110 / 100

    with open(filename, "w", encoding="utf-8") as f:
        for item, price in new.items():
            f.write(f"{item},{price:.2f}\n")
except OSError as e:
    print("File problem:", e.strerror)
else:
    print("Prices updated")
```

```text
Prices updated
```

Now `prices.txt` contains:

```text
momo,198.00
tea,33.00
thukpa,220.00
```

The first `with` stores the three items. The second reads them back and calculates 110% of each price, for example 180 × 110 / 100 = 198. The third replaces the file with the new prices, written with two decimal places. If any step meets a file problem, the `except` clause prints the reason, and the file that was open has already been closed.

**Q13.** Marking points: (a) five problems, each explained (5 marks); (b) corrected program (3 marks) with sample runs (1 mark); (c) reason (1 mark).

(a) Any five:

- `name + "," + int(marks)` adds a string and an int, so every run with valid marks raises a TypeError. This is why nothing is ever written.
- Mode `"w"` empties the class file on every run, so old records are lost. It should be `"a"`.
- `except Exception` comes first, so it also catches the ValueError; the second clause can never run, and `abc` gives the wrong message `File error`.
- `except Exception` hides the real cause: a programming mistake (TypeError) is reported as a file error.
- There is no `encoding`, so before Python 3.15 a Nepali name raises a UnicodeEncodeError on Windows.
- If `write()` fails, `f.close()` is skipped. `with` would close the file.
- There is no `\n`, so records would be joined on one line.

(b) The corrected program:

```python
# roll_add_fixed.py - check first, then append one record
try:
    name = input("Name: ")
    marks = int(input("Marks: "))
    if not 0 <= marks <= 100:
        raise ValueError(f"{marks} is not from 0 to 100")
    with open("class_marks.txt", "a", encoding="utf-8") as f:
        f.write(f"{name},{marks}\n")
except ValueError as e:
    print("Not saved:", e)
except OSError as e:
    print("File problem:", e.strerror)
else:
    print("Saved")
```

```text
Name: सीता
Marks: 85
Saved
```

```text
Name: Ram
Marks: abc
Not saved: invalid literal for int() with base 10: 'abc'
```

```text
Name: Hari
Marks: 120
Not saved: 120 is not from 0 to 100
```

Now `class_marks.txt` contains:

```text
सीता,85
```

(c) The marks are converted and checked **before** the file is opened, so bad input never reaches the file. Mode `"a"` keeps every old record and only adds at the end, and `with` closes the file so that the new record is saved.

## Further reading
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the part on exceptions and tools (`try`, `raise`, exception classes, `with`) and the material on files and Unicode.
- Eric Matthes, *Python Crash Course: A Hands-On, Project-Based Introduction to Programming* (2nd Edition, No Starch Press): the material on files and exceptions.
- Al Sweigart, *Automate the Boring Stuff with Python* (2nd Edition, No Starch Press): the material on reading and writing files and on debugging.
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a quick reference for the `try`, `raise` and `with` statements, built-in exceptions and file methods.
- The official documentation at docs.python.org: Tutorial, "Errors and Exceptions" and "Input and Output"; Library Reference, "Built-in Exceptions" (the full family tree) and `open()` under "Built-in Functions".
