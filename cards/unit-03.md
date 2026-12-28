# Unit 3: Exception Handling and File Handling — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 3.1 Kinds of error | 25 min | Easy | the traceback line is not always the line to fix | Classify errors, read a traceback |
| 3.2 The full try statement | 35 min | Medium | thinking Python goes back to the failed line | `speed.py` with all four parts |
| 3.3 Several exceptions | 30 min | Medium | a parent clause above its child | `pick.py`: tuple form plus a clause |
| 3.4 Raising your own exception | 30 min | Hard | confusing `raise` with `print` or `return` | `bus_seats.py` exception with data |
| 3.5 File modes and encoding | 30 min | Medium | `"w"` empties on opening; `r+` vs `w+` | Choose and justify modes |
| 3.6 Reading files | 30 min | Medium | where to put the `try` in the loop | `longest.py`; harden `sales_report.py` |
| 3.7 Writing and appending | 20 min | Medium | append does not start a new line | `log_visit.py`; read-change-write |
| 3.8 File exceptions | 40 min | Hard | UnicodeDecodeError is not an OSError | Attack the program |
| 3.9 The with statement | 60 min | Medium | "`with` handles the error" | Repair `roll_add.py` (Q13) |

**Needs from before:** Python I Unit 7 (files, one `try`/`except`); Unit 1 `strip()`, `split()`, loops, f-strings; Unit 2 classes, inheritance, `super()` and exceptions as a class family. **Sets up:** Unit 6 (database errors) and Unit 7 (lost connections).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.1 Kinds of error

*25 min · Session 1 · Easy*

::: keyidea
Syntax errors stop a program from starting, exceptions stop it while it runs, and logic errors do not stop it at all.
:::

**Open with.** Result day: the program reads 500 marks, line 312 says `absent`, and it crashes. 188 students get no result because of one word (Figure 3.1). Then run `average_bug.py` and ask "Is this correct?" before saying anything: it prints `Average: 115.0`, not 80.

**Board example.** The three-column table: syntax error (missing `:`, found before running), exception (`10 / 0`, traceback), logic error (wrong formula, no message). Then `fee_call.py`: pairs read the traceback **bottom up**. Last line = *what* (ZeroDivisionError); entry above = *where* (line 3); upwards = *who called* (the `0` came from line 9).

**Ask the class.**

1. "Classify: `print("Hi"`, `int("12.5")`, area as `length + width`." → **syntax error, exception (ValueError), logic error**. Calling the third an exception means they think every mistake gives a message.
2. "Which kind of error gives no message?" → **logic error**. Any other answer: re-run `average_bug.py`.
3. "`marks["Hari"]` with no key `"Hari"`?" → **KeyError**. IndexError means they mix up lists and dictionaries.

::: misconception
"The line named in the traceback is the line to correct." It is where Python *noticed* the problem. Give one routine and make students say it aloud: last line *what*, entry above *where*, then upwards *who called*.
:::

**Check before moving on.** "In `fee_call.py`, why is `End` not printed if you add `print("End")` as the last line?" (the exception from line 9 is not handled, so the program stops there)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Write three two-line programs, one for each kind of error, and for each say how it is found and how it is cured. *Rubric: correct example (1 each), found/cure stated (1 each).*
- **Stretch:** Write a program where the traceback names a correct line and the bad value comes from two calls earlier, like `fee_call.py`. Explain which line to fix.

**Use.** Notes 3.1, Figure 3.1, common exceptions table · Exam: Q1, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2 The full try statement

*35 min · Session 1 · Medium*

::: keyidea
`try` holds the risky code, `except` handles a matching exception, `else` runs on success, and `finally` runs always. After an exception Python **never goes back** into the `try` block.
:::

**Open with.** "A user types `four` instead of `4`. Must the whole program die?" Then draw Figure 3.2 and keep it up.

**Board example.** `share_bill.py`: students predict all three calls before you run. `"4"` → try, else, finally. `"four"` → except, finally (rest of `try` and `else` skipped). `"0"` → ZeroDivisionError matches nothing: `finally` runs, then the traceback; `End of program` never prints. Step through the third call on the interactive page. Then type `ask_marks.py` and try `abc`, then `78`.

**Ask the class.**

1. ConcepTest 1: `print("A")`, `int("x")`, `print("B")` in `try`, then except C, else D, finally E. → **A C E**. "A B C E": thinks Python returns to `try`. "A C D E": thinks `else` runs whenever the program continues. "C E": thinks a failed `try` is undone.
2. "Which blocks run for `share(900, "-3")`?" → **try, else, finally**. Python sees no error; a negative share is a logic problem your own check must catch.
3. "Why is `break` in `ask_marks.py` in `else`?" → **so the loop ends only on good input**. In `finally` it would end after `abc`, and `marks` would raise a NameError.

::: misconception
"After `except`, Python returns to the line that failed." Compare a missed bus: you take another way, the bus does not come back. If you want another chance, you need a loop, as in `ask_marks.py`.
:::

**Check before moving on.** "When does `else` run, and when does `finally` run?" (`else` only if `try` had no exception; `finally` always)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** The `speed.py` "Your turn": `speed(km, hours)` with all four parts, called with `(150, 5)` and `(80, 0)`. *Rubric: correct order of parts (1), right exception named (1), `else` prints the speed (1), `finally` prints `Checked` (1).*
- **Stretch:** Practice Q7: explain all four parts with an example, and say which blocks run for success, a handled and an unhandled exception.

**Use.** Notes 3.2, Figure 3.2 · Interactive: Paths through try, except, else and finally · Exam: Q2, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3 Several exceptions

*30 min · Session 2 · Medium*

::: keyidea
Only the **first** matching `except` clause runs, and a clause matches its class **and all its subclasses**. So write the most specific exceptions first, the general ones last.
:::

**Open with.** A canteen order can fail because the item is not on the menu, or because the quantity is not a number. Each problem needs its own message.

**Board example.** `canteen_order.py`: `except KeyError` for `"pizza"`; the tuple `except (ValueError, TypeError) as e` for `"two"` and `None`, same message, `type(e).__name__` names the class. Draw Figure 3.3, then run `wrong_order.py`: `except Exception` above `except ZeroDivisionError` prints `Something went wrong`, and Python gives no warning.

**Ask the class.**

1. "`except LookupError:` then `except KeyError:`. What is wrong?" → **LookupError is the parent, so the KeyError clause never runs**. If they see nothing wrong, go back to the family tree.
2. ConcepTest 2: `read()` raises a ValueError inside `try … except KeyError`; the caller has `except ValueError: print("two")`, then `print("three")`. → **`two`, `three`**. "`one`": thinks any `except` catches anything. Traceback: thinks it must be caught where it happens; it propagates.
3. "`order("pizza", "two")`: how many messages?" → **one, `Sorry, no pizza today`**. `menu[item]` fails first; `int("two")` never runs.

::: misconception
"`except Exception: pass` makes my program safe." It makes it silent. Run a misspelt name inside such a `try`: nothing prints. "You have not repaired the fire. You have switched off the alarm." Child before parent: house number before city.
:::

**Check before moving on.** "`except Exception:` is above `except ValueError:`. What is wrong?" (the second can never run)

**Assign.**

- **Easy:** Practice Q3, Q6.
- **Core:** The `pick.py` "Your turn": tuple clause for ValueError and IndexError, separate clause for ZeroDivisionError; test `"0"`, `"1"`, `"7"`, `"x"`. *Rubric: tuple with brackets (1), separate clause (1), correct output for the four inputs (2).*
- **Stretch:** Explain why the order of the clauses in `pick.py` does not matter, but in `wrong_order.py` it does.

**Use.** Notes 3.3, Figure 3.3, forms-of-except table · Exam: Q3, Q6, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4 Raising your own exception

*30 min · Session 2 · Hard*

::: keyidea
Use `raise` to report a broken rule that only you know. A custom exception inherits from `Exception` and stores data in `__init__`, so the handler can **act** on it.
:::

**Open with.** Python knows `10 / 0` is wrong. It does not know that selling 5 samosas when 3 are left is wrong. That is *your* rule. Run `set_marks(78)`, then `set_marks(120)` in the shell.

**Board example.** `stock_sale.py` with Figure 3.4. `OutOfStockError(item, left)` calls `super().__init__(f"only {left} {item} left")` and sets `self.left`. Orders 7, 5, −2 give: `Sold 7`, `Sorry, only 3 samosa left`, `Sold 3`, `Wrong order: quantity must be above 0`, `Stock: {'samosa': 0}`. Ask: "Who finds the problem? Who decides what to do?" (`sell()` detects; the caller decides.)

**Ask the class.**

1. "How many samosas are in stock just after the order for 5 is refused?" → **3**. `raise` left `sell()` before the subtraction. "Zero" or "−2" means they think the stock changed first.
2. "If `super().__init__()` had no message, what would `print("Sorry,", e)` lose? Would the resale work?" → **only `Sorry,` prints; the resale still works, because it uses `e.left`**.
3. "Why is `print("Wrong"); return None` worse than raising?" → **the caller may not test the result and carry on as if it worked**. A printed message is read by a person; an exception is read by the calling code.

::: misconception
"`raise` and `return` do the same job." `return` hands a result to the caller. `raise` starts an error that stops the program unless someone catches it. Point at `e.left`: no printed message could let the handler sell again.
:::

**Check before moving on.** "Write one line that raises a ValueError with the message `age must be above 0`." (`raise ValueError("age must be above 0")`)

**Assign.**

- **Easy:** Write `set_age(a)` that raises a ValueError with the message `age must be above 0` when `a` is 0 or less; call it with 20 and −1 inside a `try`.
- **Core:** The `bus_seats.py` "Your turn": `BusFullError` stores `extra`; `book(28)`, `book(34)`. *Rubric: inherits from `Exception` (1), `super().__init__` with message (1), `self.extra` stored (1), handler prints `e.extra` (1).*
- **Stretch:** Practice Q8 (`PasswordError` with a list of all broken rules).

**Use.** Notes 3.4, Figure 3.4 · Exam: Q8, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.5 File modes and encoding

*30 min · Session 3 · Medium*

::: keyidea
Choose the mode by what must happen to the old contents: `r` reads them, `a` keeps them, `w` destroys them, `x` refuses to touch them. For text, always write `encoding="utf-8"`.
:::

**Open with.** "One wrong letter in `open()` can erase a year of records." Then show the mode table and Figure 3.5.

**Board example.** Students type the mode `x` example twice: the first creates `result.txt`, the second gives FileExistsError, so the old result is safe. Then `win.txt`: written as `b"momo\r\n"`, read back in `rb` as `b'momo\r\n'`, in text mode as `'momo\n'`. Then `नेपाल` read with `utf-8` (correct) and `cp1252` (`'à¤¨à¥‡'`).

**Ask the class.**

1. "Which mode creates a file but refuses to touch an existing one?" → **`x`**. "`w`" means they have forgotten that `w` truncates.
2. "`marks.txt` opened with `"w"`, then `f.read()`. Two problems?" → **the marks are emptied at once, and `w` cannot read (`not readable`)**.
3. "Why is `encoding="utf-8"` with `"rb"` an error?" → **binary mode gives raw bytes, so there is nothing to decode; Python raises a ValueError**.

::: misconception
"`r+` and `w+` are the same, both read and write." `w+` empties the file as soon as it opens; `r+` keeps it but needs an existing file. Show it: open a spare file with `"w"`, write nothing, close it, and look. It is empty.
:::

**Check before moving on.** "Which mode lets you change the first line of an existing file without emptying it?" (`r+`, and the new text must be the same length in bytes)

**Assign.**

- **Easy:** Practice Q4, Q5.
- **Core:** The modes "Your turn" plus three of your own: for each task, a mode and a one-line reason. *Rubric: right mode (1 each), reason mentions old contents or bytes (1 each).*
- **Stretch:** Practice Q9: the modes `r`, `w`, `a`, `x`, `r+`, and text versus binary.

**Use.** Notes 3.5, Figure 3.5, mode table, text vs binary table · Exam: Q4, Q5, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.6 Reading files

*30 min · Session 3 · Medium*

::: keyidea
Read text files with `for line in f:`, strip each line, and put the `try` **inside** the loop so that one bad line cannot stop the rest.
:::

**Open with.** "A sales file has a million lines. Must all of them be in memory to add up one column?" Then solve the result-day problem from 3.1.

**Board example.** Students make `sales.txt` (`momo,1800`, `tea,absent`, blank, `thukpa,1200`, `samosa`) and write `sales_report.py` with Figure 3.6 beside them. `enumerate(f, start=1)` numbers lines; `strip()` makes a blank line `""`, skipped with `continue`. Output: `Line 2 skipped: tea,absent`, `Line 5 skipped: samosa`, `Total: Rs 3000` (1800 + 1200). One ValueError covers both `int("absent")` and unpacking `samosa` into two names.

**Ask the class.**

1. "If the whole loop were inside one `try`, what is printed?" → **`Line 2 skipped: tea,absent`, then `Total: Rs 1800`**. Line 2 jumps out of the loop; lines 3 to 5 are never read. Have them move the `try` and run it.
2. "Which tool for a 5 GB log file?" → **`for line in f:`**, one line in memory. `read()` or `readlines()` loads it all.
3. "Why does `print(line)` without `strip()` leave blank lines?" → **each line already ends in `\n`, and `print()` adds another**.

::: misconception
"I can loop over the same open file twice." After the first loop the position is at the end, so the second loop gets nothing. Call `f.seek(0)` (Python I, Unit 7) or open the file again.
:::

**Check before moving on.** "Why is the `try` in `sales_report.py` inside the loop?" (so one bad line does not end the loop)

**Assign.**

- **Easy:** The `longest.py` "Your turn" (expected: `thukpa,1200 11`).
- **Core:** Practice Q10 (`marks.csv` with messy names: title case, skip bad marks). *Rubric: `with` and UTF-8 (1), split each line (1), clean the name (1), `try` inside the loop (1), output (1).*
- **Stretch:** Make `sales_report.py` also report the number of skipped lines at the end.

**Use.** Notes 3.6, Figure 3.6, reading tools table · Exam: Q10, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.7 Writing and appending

*20 min · Session 4 · Medium*

::: keyidea
Append new records with `"a"`. To change an old record, **read everything, change it in memory, and write everything back** with `"w"`.
:::

**Open with.** "Sita has paid her fee, so one line of the dues file must change. Can you change just one line inside a text file?"

**Board example.** Run `dues_add.py`, open `dues.txt`, run it again: six lines. Delete `dues.txt`, run `dues_add.py` once, then `dues_pay.py`: Ram goes from 800 to 300, `Updated 3 records`. Draw Figure 3.7. Point out: `write()` adds no `\n`; `print(..., file=f)` adds it. Read first, then open with `"w"`; the other order empties the file before you read it.

**Ask the class.**

1. ConcepTest 3: `log.txt` holds `old` with no newline; append `"new\n"`. → **`oldnew` on one line**. Two lines: thinks append starts a new line. `new` only: confuses `a` with `w`.
2. "`dues["Ram"]` uses a name not in the file. Is the file damaged?" → **no; KeyError stops the program before the file is opened with `"w"`**.
3. "Why not change one line in place?" → **a shorter or longer line leaves old characters behind or overwrites the next line**.

::: misconception
"Append mode starts a new line for me." It starts right after the last character. End every record with `\n`, and show ConcepTest 3 on a real file.
:::

**Check before moving on.** "Put in order: open with `"w"`, change the data, read the file." (read, change, open with `"w"`)

**Assign.**

- **Easy:** Write one statement that saves `["a", "b"]` to an open file `f` as two lines.
- **Core:** The `log_visit.py` "Your turn": append two names, count the lines, and say what the first and second runs print. *Rubric: mode `"a"` (1), `\n` on each record (1), correct count (1), second run explained (1).*
- **Stretch:** Practice Q12 (store three prices, raise each by 10%, handle file exceptions with `with`).

**Use.** Notes 3.7, Figure 3.7, write vs append table · Exam: Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.8 File exceptions

*40 min · Session 4 · Hard*

::: keyidea
Most file problems are **OSErrors**, so handle the specific ones first, then `OSError` for the rest. An undecodable file raises UnicodeDecodeError, which is a **ValueError**, not an OSError.
:::

**Open with.** "Your program works on your laptop. On the lab PC the file is in another folder, or open in Excel, or not text at all." Even correct code can fail.

**Board example.** The table of file exceptions and parents. Run `make_tests.py`, then `load_marks.py` with Figure 3.8: `[78, 92]`; `mark.txt: not found…`; `photo.jpg: not a UTF-8 text file`; `word.txt: invalid literal…`. Child before parent, twice: FileNotFoundError before OSError, UnicodeDecodeError before ValueError. Locked-file demo on a **copy** of a CSV open in Excel, with mode `"a"`, never `"w"`; or `locked.py` from the guide (checked on Linux only).

**Ask the class.**

1. "A user has `marks.csv` open in Excel. Which exception? Does `except OSError` catch it?" → **PermissionError; yes, it is a child of OSError**. Not checked on a real Windows PC: try it first.
2. "Why would the UnicodeDecodeError clause never run if `except ValueError` came first?" → **it is a descendant of ValueError**.
3. "Why does `load_marks()` not use `except Exception`?" → **it would hide bugs like a NameError and give a wrong message about the file**.

::: misconception
"If I check that the file exists first, I do not need `try`." It can be deleted or locked between the check and `open()`, or be unreadable. Many "not found" errors are a wrong folder or `sales.txt.txt`: turn on file name extensions.
:::

**In-class activity (20 min, Attack the program).** Groups of four, two pairs, on a copy of `sales_report.py`. Attack (8): make a bad `sales.txt` for the other pair, predicting the result. Record (3) on the board. Defend (9): repair against two attacks. Best attacks: `tea,-500` and `,500` give a wrong total with no message, so the program must `raise` its own error.

**Check before moving on.** "Is a PermissionError caught by `except OSError`?" (yes; it is a child)

**Assign.**

- **Easy:** The `new_report.py` "Your turn".
- **Core:** Repair `sales_report.py` against every attack in the table. *Rubric: outer `try` for file problems (1), inner `try` per line (1), rejects negative or empty data with `raise` (1), clauses in correct order (1).*
- **Stretch:** Explain why the repaired program needs two `try` statements.

**Use.** Notes 3.8, Figure 3.8, file exceptions table · Exam: Q12, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.9 The with statement

*60 min · Session 5 · Medium (30 min topic, 30 min unit review)*

::: keyidea
`with` guarantees cleanup; `try`/`except` handles the error. A reliable file program uses **both**.
:::

**Open with.** "An exception strikes before `f.close()`. The file stays open and your last lines may not be saved. How can you be sure it closes?" Run `two_ways.py`: `try`/`finally` and `with` both print `True True`.

**Board example.** `with_error.py`: the second `write(35)` raises a TypeError; `with` closes the file first (saving `momo,180`), then the exception reaches the `except` **outside**. Draw Figure 3.9. Then `lab_door.py`: students write the order of the six output lines before running. `__exit__` returns nothing, so the error continues to `Handled outside`.

**Ask the class.**

1. ConcepTest 4: `with open("t.txt", "w")`, write `momo`, then `int("x")`, then `print("saved")`. → **stops with a ValueError; the file holds `momo`**. "`saved` printed": thinks `with` handles it. Empty file: thinks an error cancels writing. File open: forgets `with` closes it.
2. "Which part of a `try` statement does `with` replace?" → **the `finally` that closes the file**, not `except`.
3. "`with open("none.txt") as f:` and the file is missing?" → **FileNotFoundError before the block starts; nothing to close**. Put the `with` inside a `try`.

::: misconception
"`with open(...)` handles the exception, so I do not need `try`." It only cleans up; without an `except` the program still stops. Say: `with` = cleanup, `try` = handling.
:::

**Check before moving on.** "An exception happens inside a `with open(...)` block. Is the file closed? Does the program continue?" (closed; it stops unless there is a handler)

**Assign.**

- **Easy:** The `copy_upper.py` "Your turn".
- **Core:** Practice Q13 in pairs: find five problems in `roll_add.py`, repair it, run it for `सीता`/85, `Ram`/`abc`, `Hari`/120. *Rubric: five problems explained (5), corrected program (3), sample runs (1), why old records are safe (1).*
- **Stretch:** The "Attendance register" assignment from the teacher guide.

**Use.** Notes 3.9, Figure 3.9 · Exam: Q7, Q11 (marking points review), Q12, Q13.
