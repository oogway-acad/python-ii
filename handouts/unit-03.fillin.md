# Unit 3: Exception Handling and File Handling

## Session 1: Errors and the full try statement (3.1, 3.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{syntax error}} breaks Python's grammar and is found before any line runs. An {{exception}} happens while the program runs. A {{logic error}} gives a wrong answer with no message, so it is the most dangerous.

**2.** `print("Average:", maths + science / 2)` with 70 and 90 prints {{115.0}}. The correct average is {{80}}; the code needs {{brackets}}: `(maths + science) / 2`.

**3.** An unhandled exception passes to the caller: it {{propagates}}. After an `except` block, Python {{never}} goes back to the failed line. Read a traceback from the {{last line}} (what happened), then the entry just above it ({{where}}), then upwards (who called).

**4.** The four parts of `try`, in their fixed order:

| Part | Runs when |
|---------------|----------------------------------------------------------|
| `try` | always first: the code that may fail |
| `except` | {{a matching exception happens in try}} |
| `else` | {{try finished with no exception}} |
| `finally` | {{always, error or not (cleanup)}} |

**5.** Which blocks of `share_bill.py` run?

| Call | Exception | Blocks that run |
|--------------------|----------------------------|------------------------------------|
| `share(900, "4")` | none | try, else, finally |
| `share(900, "four")` | {{ValueError}} | {{except, finally}} |
| `share(900, "0")` | {{ZeroDivisionError}} | {{finally, then a traceback}} |

**6.** In `ask_marks.py`, why is `break` in `else` and not in `finally`?

::: answer 3
`else` runs only when `int()` worked, so the loop ends only with good input. In `finally`, `break` would run after `abc` too, and `print("Saved:", marks)` would raise a NameError because `marks` was never set.
:::

## Session 2: Several exceptions, and your own (3.3, 3.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Python checks the `except` clauses from top to bottom and runs only the {{first}} one that matches. A clause matches its own class and all its {{subclasses}}.

**2.** The {{tuple}} form, `except (ValueError, TypeError):`, gives several exceptions one response. Always write the {{brackets}}.

**3.** Complete `canteen_order.py` so that a missing item and a bad quantity get different messages:

```python
menu = {"momo": 180, "tea": 35}

def order(item, qty):
    try:
        print(f"{item}: Rs {menu[item] * int(qty)}")
    except {{KeyError}}:
        print(f"Sorry, no {item} today")
    except {{(ValueError, TypeError)}} as e:
        print(f"Bad quantity: {type(e).__name__}")
```

**4.** In `wrong_order.py`, `except Exception:` comes before `except ZeroDivisionError:`, so `10 / 0` prints {{Something went wrong}}. Rule: write the {{child}} before the {{parent}}. A bare `except:` even catches {{Ctrl+C}} (KeyboardInterrupt).

**5.** `raise SomeError("message")` stops the function at once, and the exception goes to the {{caller}}. A custom exception is a class that inherits from {{Exception}}.

**6.** In `stock_sale.py`, `OutOfStockError` stores `self.left`. Trace `canteen.sell("samosa", qty)` with a stock of 10:

| qty | What happens | Stock after |
|-------|--------------------------------------------|-------------|
| 7 | `Sold 7 samosa` | 3 |
| 5 | {{OutOfStockError, then Sold 3 samosa}} | {{0}} |
| -2 | {{ValueError: Wrong order}} | {{0}} |

**7.** Why is raising an exception in `sell()` better than `print("Wrong"); return None`?

::: answer 3
A printed message is read only by a person; the caller cannot tell failure from success and may go on as if the sale worked. An exception cannot be ignored by accident, and the caller can use its data (`e.left`) to decide what to do.
:::

## Session 3: Modes, encoding and reading (3.5, 3.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete the mode table.

| Mode | Read | Write | If the file exists | If it is missing |
|--------|--------|---------|------------------------------|------------------------------|
| `r` | yes | no | opens it | {{FileNotFoundError}} |
| `w` | no | yes | {{truncates it}} | creates it |
| `a` | no | yes | {{keeps it}} | creates it |
| `x` | no | yes | {{FileExistsError}} | creates it |
| `r+` | yes | yes | {{keeps it}} | FileNotFoundError |

**2.** Choose a mode: copy `photo.jpg`: read with {{rb}}, write with {{wb}}. Create `config.txt` only if it does not exist: {{x}}.

**3.** Binary mode reads exact {{bytes}}. Text mode turns bytes into characters with an {{encoding}} and translates {{line endings}}: Windows `\r\n` becomes `\n`.

**4.** Always write {{encoding="utf-8"}}. Before Python 3.15, Windows used an older default such as {{cp1252}}, which has no Nepali letters.

**5.** To read a big file one line at a time, use {{for line in f:}}. Each line ends in a {{newline}} character, so call `strip()` first.

**6.** Trace `sales_report.py` on `sales.txt`:

| No. | line | What happens | total |
|-----|---------------|-----------------------------|-------|
| 1 | `momo,1800` | added | 1800 |
| 2 | `tea,absent` | {{ValueError: Line 2 skipped}} | {{1800}} |
| 3 | (blank) | {{skipped by continue}} | {{1800}} |
| 4 | `thukpa,1200` | {{added}} | {{3000}} |
| 5 | `samosa` | {{ValueError: Line 5 skipped}} | {{3000}} |

**7.** If the whole loop were inside one `try`, what would `sales_report.py` print? Why?

::: answer 3
`Line 2 skipped: tea,absent`, then `Total: Rs 1800`. The bad line 2 jumps out of the loop to the `except`, so lines 3 to 5 are never read. The `try` must be inside the loop.
:::

## Session 4: Writing, updating, file exceptions (3.7, 3.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `f.write(s)` adds {{no}} `\n`; `print(..., file=f)` {{adds it}} for you. Running `dues_add.py` twice gives {{six}} lines, because append mode keeps the old ones.

**2.** To update a text file: {{read}} all of it, change the data in memory, then write all of it back with mode {{"w"}}. The other order would {{empty the file before you read it}}.

**3.** Complete `dues_pay.py`:

```python
dues = {}
with open("dues.txt", encoding="utf-8") as f:
    for line in f:
        name, amount = line.strip().split(",")
        dues[name] = {{int(amount)}}

dues["Ram"] -= 500

with open("dues.txt", {{"w"}}, encoding="utf-8") as f:
    for name, amount in dues.items():
        print(name, amount, sep=",", file=f)
```

**4.** `log.txt` holds `old` with no newline at the end. After appending `"new\n"` it holds {{oldnew}} on one line.

**5.** Most file problems are children of {{OSError}}. Its object stores `e.filename` and {{e.strerror}}.

| Exception | When it happens | Parent |
|---------------------|------------------------------------|--------------|
| FileNotFoundError | {{missing file or wrong folder}} | OSError |
| PermissionError | {{no right, or locked by a program}} | {{OSError}} |
| UnicodeDecodeError | {{bytes do not fit the encoding}} | {{ValueError}} |

**6.** In `load_marks()`, FileNotFoundError comes before {{OSError}}, and UnicodeDecodeError comes before {{ValueError}}.

**7.** In "Attack the program", why does `sales_safe.py` use two `try` statements?

::: answer 3
The inner `try` saves the loop from one bad line: it skips the line and goes on. The outer `try` is for problems with the whole file, such as a missing file (OSError) or a file that is not UTF-8 text.
:::

## Session 5: The with statement, and unit review (3.9)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The `with` statement always {{cleans up}} (closes the file) when its block ends. It is a short form of `try` / {{finally}}.

**2.** A context manager has two special methods: {{\_\_enter\_\_()}} runs at the start and gives the value after `as`; {{\_\_exit\_\_()}} runs at the end, error or not.

**3.** `with_error.py` prints:

```text
Error: write() argument must be str, not int
Closed? {{True}}
Saved: {{momo,180}}
```

**4.** `with` closes the file but does {{not}} handle the exception. Without an `except`, the program {{stops}}.

**5.** Write the six output lines of `lab_door.py` in order.

| Line | Output |
|------|---------------------------------------------------------------------|
| 1 | Unlock the lab |
| 2 | {{Class in progress}} |
| 3 | {{Lock the lab, error: None}} |
| 4 | {{Unlock the lab}} |
| 5 | {{Lock the lab, error: invalid literal for int() with base 10: 'ten'}} |
| 6 | {{Handled outside}} |

**6.** Name three problems in the junior's `roll_add.py`.

::: answer 4
`name + "," + int(marks)` adds a string and an int (TypeError), so nothing is written. Mode `"w"` empties the class file every run; use `"a"`. `except Exception` comes first, so the ValueError clause never runs. Also: no `encoding`, no `with`, no `\n`.
:::
