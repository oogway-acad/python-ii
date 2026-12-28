# Unit 3: Exception Handling and File Handling — Teacher Guide

## At a glance
**Hours:** 5 (five 60-minute sessions). Run all five in the computer lab if possible. If you have only two lab hours, use them for Sessions 3 and 4, where students work with real files.

**Learning objectives**
1. Classify an error as a syntax error, an exception or a logic error, and read a traceback.
2. Trace and write `try` statements with `except`, `else` and `finally`.
3. Handle several exceptions with separate clauses or a tuple, in the correct order.
4. Raise exceptions, and write an exception class that carries data.
5. Choose a file mode and encoding and justify the choice.
6. Read, write, append to and update UTF-8 text files, including Nepali text.
7. Handle file exceptions, and explain how `with` closes a file even after an error.

**Hardest ideas**
- **After an exception, Python does not go back.** The rest of the `try` block is lost (3.2 misconception).
- **A parent clause catches its children.** The order of `except` clauses decides which one runs (3.3, Figure 3.3). This needs inheritance from Unit 2.
- **`with` cleans up; it does not handle the error** (3.9 misconception).

**Try these on a Windows lab PC before Session 4.** The Windows results in this unit (`\r\n` line endings, the old cp1252 default, PermissionError) were checked by *simulating* Windows on another system, not on a real PC.
- **The locked file (3.8 "Check yourself" Q2).** The notes say that a program cannot write to a CSV file while it is open in Excel, and that Python raises a PermissionError. This was checked against documentation only. Make a **copy** of a CSV, open it in Excel, and run a program that opens it with mode `"a"`. Do not test with `"w"`: if the file is not locked, `"w"` empties it. Another spreadsheet program may behave differently. If it does not work, use `locked.py` in "Common sticking points".
- **Nepali text.** Run the `नेपाल` session of 3.5 in IDLE. If the Command Prompt shows boxes instead of letters, only the display is at fault; use IDLE.

**Language tip:** keep these on the board. *Raise = start an error.* *Handle / catch = deal with it.* *Propagate = pass it to the caller.* *Truncate = empty the file.* *Append = add at the end.*

## Session plan

### Session 1 (60 min): Errors and the full try statement (3.1, 3.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-6 | Retrieval starter: the 3 "Check yourself" questions | Before you start |
| 6-10 | Hook: 188 students get no result because of the word `absent`; Figure 3.1 | The big picture |
| 10-20 | Three kinds of error; run `average_bug.py` and ask "Is this correct?" before you say anything | 3.1 |
| 20-28 | Pairs read the `fee_call.py` traceback from the bottom up: which line failed, which line is guilty? | 3.1 |
| 28-40 | Four parts of `try`, Figure 3.2; predict the three calls of `share_bill.py` before running; step through the third call on the interactive page "Paths through try, except, else and finally" | 3.2 |
| 40-46 | ConcepTest 1: vote, pair discussion, re-vote | 3.2 |
| 46-55 | Type `ask_marks.py`; try `abc`, then `78`; 3.2 "Check yourself" Q2 | 3.2 |
| 55-60 | Exit ticket, Session 1. Homework: the `speed.py` "Your turn" | |

### Session 2 (60 min): Several exceptions, and your own (3.3, 3.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.2 "Check yourself" Q3 | 3.2 |
| 5-16 | `canteen_order.py`: separate clauses and the tuple form; Figure 3.3; `wrong_order.py` | 3.3 |
| 16-25 | "Your turn": `pick.py` in pairs | 3.3 |
| 25-30 | ConcepTest 2 | 3.1, 3.3 |
| 30-45 | `set_marks(120)`, then `stock_sale.py` with Figure 3.4. Ask: "Who finds the problem? Who decides what to do?" | 3.4 |
| 45-55 | "Your turn": `bus_seats.py` | 3.4 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Modes, encoding and reading (3.5, 3.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.3 "Check yourself" Q1 | 3.3 |
| 5-17 | Mode table and Figure 3.5; students type the mode `x` example twice | 3.5 |
| 17-23 | "Your turn" on modes: pairs hold up their mode on paper, then give the reason. Then 3.5 "Check yourself" Q1 | 3.5 |
| 23-33 | Text and binary: `win.txt`; then `नेपाल` with utf-8 and cp1252 | 3.5 |
| 33-48 | Students make `sales.txt`, then write `sales_report.py` with Figure 3.6 beside them | 3.6 |
| 48-55 | 3.6 "Check yourself" Q1: predict, then move the `try` and run it | 3.6 |
| 55-60 | Exit ticket, Session 3. Homework: the `longest.py` "Your turn" | |

### Session 4 (60 min, lab): Writing, updating, file exceptions (3.7, 3.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.6 "Check yourself" Q2 | 3.6 |
| 5-17 | Run `dues_add.py`, open the file, run it again: six lines. Delete `dues.txt`, run `dues_add.py` once, then `dues_pay.py`; Figure 3.7 | 3.7 |
| 17-22 | ConcepTest 3 | 3.7 misconception |
| 22-35 | File exceptions: `make_tests.py` and `load_marks.py`, Figure 3.8; the locked-file demo | 3.8 |
| 35-55 | In-class activity: "Attack the program" (see below) | 3.6, 3.8 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): with, and unit review (3.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.8 "Check yourself" Q1 | 3.8 |
| 5-17 | `two_ways.py`, then `with_error.py`; Figure 3.9 | 3.9 |
| 17-22 | ConcepTest 4 | 3.9 |
| 22-30 | `lab_door.py`: students write the order of the six lines first | 3.9 |
| 30-47 | Pairs: Practice Q13 (the junior's `roll_add.py`). Find five problems, then repair and run it with the three inputs | Q13 |
| 47-55 | Exam preview: marking points of Q7 and Q11 in "Answers" | Q7, Q11 |
| 55-60 | Exit ticket, Session 5; set the assignment | |

If you run late, cut `lab_door.py` and the binary part of 3.5. Do not cut the activity in Session 4.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** Which letters are printed?
```python
try:
    print("A")
    int("x")
    print("B")
except ValueError:
    print("C")
else:
    print("D")
finally:
    print("E")
```
A. A B C E  B. A C E  C. A C D E  D. C E
**Answer: B.** A: thinks Python returns to the `try` block after the handler. C: thinks `else` runs whenever the program continues. D: thinks a failed `try` block is undone, so `A` is never printed.

**ConcepTest 2.** What does this print?
```python
def read():
    try:
        return int("x")
    except KeyError:
        print("one")

try:
    read()
except ValueError:
    print("two")
print("three")
```
A. `one`, `three`  B. `two`, `three`  C. `two` only  D. a traceback
**Answer: B.** A: thinks any `except` catches any exception. C: thinks the program stops after a handled exception. D: thinks an exception must be caught in the function where it happens; it propagates to the caller.

**ConcepTest 3.** The file `log.txt` holds `old`, with no newline at the end. What does it hold after this?
```python
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("new\n")
```
A. `old` and `new` on two lines  B. `oldnew` on one line  C. `new` only  D. `newold` on one line
**Answer: B.** A: thinks append starts a new line. C: confuses `"a"` with `"w"`. D: thinks writing starts at the beginning of the file.

**ConcepTest 4.** What happens?
```python
with open("t.txt", "w", encoding="utf-8") as f:
    f.write("momo\n")
    int("x")
print("saved")
```
A. `saved` is printed; the file holds `momo`  B. The program stops with a ValueError; the file holds `momo`  C. The program stops; the file is empty  D. The program stops; the file stays open
**Answer: B.** A: thinks `with` handles the exception. C: thinks an error cancels what was written. D: thinks `close()` is skipped, as it would be without `with`.

## In-class activity
**"Attack the program"** (20 min, Session 4, groups of four: two pairs)

Both pairs have a working `sales_report.py` (3.6). Students should work on a copy of the folder.

1. **Attack (8 min).** Each pair prepares a bad `sales.txt` for the other pair. The goal is to crash the program, or to make it print a wrong total **without any message**. Before running, the pair writes down what it expects.
2. **Record (3 min).** Put the results on the board in this table.
3. **Defend (9 min).** Each pair repairs the program against at least two attacks.

Results of `sales_report.py` with a first line `momo,1800`:

| Attack | Result | Kind |
|---|---|---|
| Delete or rename `sales.txt` | FileNotFoundError, program stops | exception outside the inner `try` |
| A picture renamed to `sales.txt` | UnicodeDecodeError, program stops | not an OSError |
| `tea,1,800` | `Line 2 skipped: tea,1,800` | already handled |
| `tea,-500` | `Total: Rs 1300`, no message | **wrong data, no error** |
| `,500` | `Total: Rs 2300`, no message | **wrong data, no error** |

The last two rows are the best attacks. Python sees nothing wrong, so the program must `raise` its own error (3.4). One good repair:

```python
# sales_safe.py - sales_report.py after the attack
total = 0
try:
    with open("sales.txt", encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            line = line.strip()
            if line == "":
                continue
            try:
                item, amount = line.split(",")
                amount = int(amount)
                if item == "" or amount < 0:
                    raise ValueError("bad item or amount")
            except ValueError:
                print(f"Line {number} skipped: {line}")
            else:
                total += amount
except OSError as e:
    print("Cannot open sales.txt:", e.strerror)
except UnicodeDecodeError:
    print("sales.txt is not a UTF-8 text file")
else:
    print("Total: Rs", total)
```

With the lines `momo,1800`, `tea,-500` and `,500` it prints:

```text
Line 2 skipped: tea,-500
Line 3 skipped: ,500
Total: Rs 1800
```

Ask at the end: "Why are there two `try` statements?" The inner one saves the loop from one bad line; the outer one is for problems with the whole file.

## Exit ticket
**Session 1**
1. Which kind of error gives no message? *(logic error)*
2. When does `else` run, and when does `finally` run?

**Session 2**
1. `except Exception:` is written above `except ValueError:`. What is wrong? *(the second can never run)*
2. Write one line that raises a ValueError with the message `age must be above 0`. *(`raise ValueError("age must be above 0")`)*

**Session 3**
1. Which mode creates a file but refuses to touch an existing one? *(`x`)*
2. Why is the `try` in `sales_report.py` inside the loop?

**Session 4**
1. Put in order: open with `"w"`, change the data, read the file. *(read, change, open with `"w"`)*
2. Is a PermissionError caught by `except OSError`? Why? *(yes; it is a child)*

**Session 5**
1. An exception happens inside a `with open(...)` block. Is the file closed? Does the program continue? *(closed; it stops unless there is a handler)*
2. Why should you always write `encoding="utf-8"`?

## Common sticking points
- **"Python will go back and try again."** Compare with a missed bus: you take another way, and the bus does not come back. If you want another chance, you need a loop (`ask_marks.py`).
- **Traceback fear.** Give one routine and repeat it: last line, *what* happened; the entry above it, *where*; then upwards, *who called*. Let students read it aloud.
- **`except Exception: pass` "fixes" everything.** Run a program with a misspelt name inside such a `try`. It prints nothing. Say: "You have not repaired the fire. You have switched off the alarm."
- **`raise` and `print` confused.** A printed message is read by a person; an exception is read by the *calling code*. In `stock_sale.py` the handler uses `e.left` to sell again. No printed message could do that.
- **Which clause goes first?** Use an address: house number before city. If you ask "Is he from Nepal?" first, you never reach "Is he from ward 5?". Child before parent.
- **A lost file.** Many "not found" errors are only a wrong folder or hidden extensions (`sales.txt.txt`). In the lab, save programs and data in one folder, and turn on *File name extensions* in Windows Explorer.
- **`"w"` destroys on opening, not on writing.** Open a file with `"w"`, write nothing, close it, and look: it is empty. Use a file nobody needs.
- **No Excel, or Excel does not lock the file?** This demo gives the same exception. Here the file is read-only instead of locked:

  ```python
  # locked.py - a read-only file gives the same exception as a locked one
  import os, stat

  with open("marks.csv", "w", encoding="utf-8") as f:
      f.write("Sita,78\n")
  os.chmod("marks.csv", stat.S_IREAD)                    # make it read-only
  try:
      with open("marks.csv", "a", encoding="utf-8") as f:
          f.write("Ram,64\n")
  except OSError as e:
      print(type(e).__name__, "|", e.strerror)
  os.chmod("marks.csv", stat.S_IREAD | stat.S_IWRITE)    # normal again
  ```

  ```text
  PermissionError | Permission denied
  ```

  It was run on Linux only, so try it on the lab PC too. Run it in an empty folder: it replaces any `marks.csv` there. `os.chmod` is not in the notes; show the demo, do not teach it.

## Assignment idea
**"Attendance register"** (take-home or lab, 1 week)
Write `register.py`. It reads `students.txt`, where each line is `name,present,total`. It skips blank lines, reports bad lines with their line number, and writes `report.txt` with each name and the attendance percentage. Write a custom exception `AttendanceError`, raised when `present` is more than `total`, that stores the two numbers. A missing file gives a clear message. At least one name must be in Nepali. Each run also appends one line to `runs.log` with the number of good and bad lines.
- Submit the program, a `students.txt` with at least three different bad lines, and the `report.txt` and `runs.log` after two runs.
- In 60-100 words: why is `report.txt` opened with `"w"` but `runs.log` with `"a"`, and why is the order of your `except` clauses correct?

**Rubric (10 marks):** reading with the `try` inside the loop (2); custom exception with data, raised and handled (2); file exceptions in the correct order (2); correct modes, `with` and UTF-8 (2); test file with real bad lines (1); explanation (1).
