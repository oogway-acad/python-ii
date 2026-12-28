# Unit 1: Python Fundamentals Review — Teacher Guide

## At a glance
**Hours:** 6 (six 60-minute sessions). Sessions 1 and 5 can run in a classroom with a projector. Run Sessions 2, 3, 4 and 6 in the computer lab if you can.

The class has finished Python I, so do not re-teach it. Most of this unit is recall. **Spend the time on two new parts: string methods in depth (1.3) and output formatting (1.5).** They get about half of the six hours.

**Learning objectives**
1. Describe Python's main features and explain why a SyntaxError stops a whole script.
2. Choose a list, tuple, set or dictionary and justify the choice.
3. Clean and rebuild text with slicing and string methods.
4. Read and convert input; format output with `sep`, `end`, f-strings and `str.format()`.
5. Predict the value of expressions with all the main operators.
6. Trace program flow and explain how indentation forms blocks.
7. Write programs with `if`, `match`, `while`, `for`, `range()`, `break` and `continue`.

**Hardest ideas**
- **String methods return a new string.** Students write `name.upper()` and expect `name` to change (1.3 misconception).
- **The order inside a format specification.** `{amount:*>12,.2f}` packs six parts after one colon (1.5, Figure 1.5).
- **`x == 1 or 2` is always true** (1.6 misconception, Practice Q7).

**Warn the class on day one: file names.** A script named after a standard module breaks other programs run from the same folder. Tell students never to save a file as `email.py`, `trace.py`, `random.py`, `string.py` or `calendar.py`. This unit makes the mistake tempting, because it builds an email address and traces a loop; the notes use `make_email.py` and `trace_even.py` for this reason. A demo is in "Common sticking points".

**Before Session 5:** run `python --version` on one lab PC. `match` (1.9) needs Python 3.10 or newer. Outputs in the notes come from 3.12.

**Language tip:** keep these on the board. *Mutable = can be changed.* *Slice = a piece of a string.* *Substring = a string inside another.* *Iterate = go through one by one.* *Width = the minimum number of characters.*

## Session plan

### Session 1 (60 min): How Python runs; data structures (1.1, 1.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-8 | Retrieval starter: the 3 "Check yourself" questions, on paper, alone | Before you start |
| 8-12 | Hook: the canteen bill; Figure 1.1; where the course is going | The big picture |
| 12-24 | Mini-lecture: compiler, bytecode, PVM, Figure 1.2. Students predict the output of `start.py` and `bill_error.py` before you run them | 1.1 |
| 24-30 | 1.1 "Check yourself" Q1 and Q2 in pairs | 1.1 |
| 30-35 | The file-name warning, with the live demo | |
| 35-47 | Recall: pairs fill the list/tuple/set/dict table from memory, then compare with the notes; `{}` is a dict | 1.2 |
| 47-55 | Worked example "Choosing structures for a canteen order"; then the library "Your turn" | 1.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Slicing and string methods (1.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.2 "Check yourself" Q2 and Q3 | 1.2 |
| 5-17 | Index and slice table for `Pokhara`; students type the slices at `>>>` and predict each first | 1.3 |
| 17-22 | 1.3 "Check yourself" Q1 (`"mandu"` two ways) | 1.3 |
| 22-28 | Strings are immutable: `city[0] = "P"`, then the repair | 1.3 |
| 28-34 | ConcepTest 1: vote, pair discussion, re-vote | 1.3 misconception |
| 34-48 | Methods at `>>>`: case, cleaning, searching, testing. Each pair explains one row of the methods table to the class | 1.3 |
| 48-55 | "Your turn": mask the phone number | 1.3 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): split and join; input and output (1.3, 1.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: `find()` or `index()`? (1.3 "Check yourself" Q3) | 1.3 |
| 5-15 | `split()` and `join()`, Figure 1.3; `split()` against `split(" ")`; 1.3 "Check yourself" Q2 | 1.3 |
| 15-28 | Worked example "Building a college email from a messy name" (`make_email.py`): type, run, then use your own name with a middle name | 1.3 |
| 28-38 | `input()` returns a string, Figure 1.4; `sep` and `end`: predict `sep_end.py` line by line | 1.4 |
| 38-45 | Worked example "Two numbers typed on one line"; then 1.4 "Check yourself" Q2 | 1.4 |
| 45-55 | Pairs start Practice Q10 (`id_card.py`); finish at home | Q10 |
| 55-60 | Exit ticket, Session 3 | |

### Session 4 (60 min, lab): Output formatting (1.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.4 "Check yourself" Q1 (`xy!z`) | 1.4 |
| 5-17 | Build one f-string in five steps (see "Common sticking points"); Figure 1.5; show each part on the interactive page "Format specification builder" | 1.5 |
| 17-22 | ConcepTest 2 | 1.5 |
| 22-32 | Worked example "An aligned canteen bill with VAT": plan the widths on the board first (18 + 4 + 8 + 10 = 40), then run `canteen_bill.py` | 1.5 |
| 32-48 | In-class activity: "From messy to neat" (see below) | 1.3, 1.5 |
| 48-55 | `str.format()` and the three-ways table; 1.5 "Check yourself" Q2 | 1.5 |
| 55-60 | Exit ticket, Session 4. Homework: the mark-lines "Your turn" | |

### Session 5 (60 min): Operators, flow, indentation, if (1.6 to 1.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.5 "Check yourself" Q1 | 1.5 |
| 5-17 | Quick recall of the operator table; `-7 // 2`, short-circuit; Figure 1.6 and the scholarship line | 1.6 |
| 17-23 | ConcepTest 3 | 1.6 misconception |
| 23-33 | Figure 1.7; pairs make the trace table for `halving.py` ("Your turn") | 1.7 |
| 33-39 | `indent_a.py` and `indent_b.py` side by side: predict both | 1.8 |
| 39-55 | Truth values; Figure 1.8; `courier.py`; `match` with `menu.py`; pairs write the grade "Your turn" on paper | 1.9 |
| 55-60 | Exit ticket, Session 5 | |

### Session 6 (60 min, lab): Loops, range, break and continue (1.10 to 1.13)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.9 "Check yourself" Q1 (courier, 1 kg and 5 kg) | 1.9 |
| 5-15 | `while` with `fee_growth.py`, Figure 1.9; the halving "Your turn" | 1.10 |
| 15-27 | `for` with `report.py`, Figure 1.10, `enumerate()`; the prices "Your turn" | 1.11 |
| 27-34 | `range()` table; 1.12 "Check yourself" Q1 and Q2 | 1.12 |
| 34-46 | `break`, `continue`, loop `else`: Figure 1.11, run `atm_pin.py` both ways, then `class_average.py` | 1.13 |
| 46-50 | ConcepTest 4 | 1.13 |
| 50-55 | Exam preview: Q14 (the junior's mess bill); pairs find the first error only | Q14 |
| 55-60 | Exit ticket, Session 6; set the assignment and the rest of Q14 | |

If you run late, cut the 1.2 recall and the 1.12 table, not the typing in 1.3 and 1.5.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** What does this print?
```python
name = "  sita "
name.strip().upper()
print(f"[{name}]")
```
A. `[SITA]`  B. `[sita]`  C. `[  sita ]`  D. an error
**Answer: C.** A: believes methods change the string itself. B: believes `strip()` changes it but `upper()` does not. D: thinks a result that is not stored is an error; Python simply throws it away.

**ConcepTest 2.** What does `print(f"[{'Kathmandu':5}]")` print?
A. `[Kathm]`  B. `[Kathmandu]`  C. `[     Kathmandu]`  D. a ValueError
**Answer: B.** A: thinks width cuts the text; it is a *minimum*. C: thinks 5 means "add 5 spaces". D: thinks the text must fit the width.

**ConcepTest 3.** What does this print?
```python
choice = 5
if choice == 1 or 2:
    print("Momo")
else:
    print("Tea")
```
A. `Momo`  B. `Tea`  C. a SyntaxError  D. nothing
**Answer: A.** B: reads the line as English, "is choice 1 or 2?". C: expects Python to refuse it; the grammar is correct. D: thinks an unclear condition runs neither block.

**ConcepTest 4.** What does this print?
```python
for n in [3, 8, 5]:
    if n % 2 == 0:
        break
    print(n)
else:
    print("done")
```
A. `3`  B. `3` and `5`  C. `3` and `done`  D. `3` and `8`
**Answer: A.** B: confuses `break` with `continue`. C: thinks a loop's `else` always runs at the end. D: thinks `break` finishes the current pass first.

## In-class activity
**"From messy to neat"** (16 min, Session 4, pairs at one PC)

Give each pair this list: `raw = ["  sita KUMARI ,78", "RAM  thapa,64.5", " gita rai ,  91 "]`. Show the target output. The pair must produce it exactly.

```text
Sita Kumari      78.0
Ram Thapa        64.5
Gita Rai         91.0
```

1. **Plan on paper (4 min):** which methods clean the name, and what are the two widths? (15 left, 6 right.)
2. **Write and run (9 min).** One student types, the other reads; change after the first correct line.
3. **Compare (3 min):** one pair explains why two spaces inside `RAM  thapa` became one.

Expected program:

```python
# result_list.py - clean messy lines and print an aligned list
raw = ["  sita KUMARI ,78", "RAM  thapa,64.5", " gita rai ,  91 "]
for line in raw:
    name, marks = line.split(",")
    name = " ".join(name.split()).title()
    print(f"{name:<15}{float(marks):>6.1f}")
```

Two common errors: using `strip()` alone, which leaves the double space inside the name, and formatting `marks` before `float()`, which gives a ValueError. Unit 3 uses the same steps on lines from a file (Unit 3, Q10).

## Exit ticket
**Session 1**
1. Line 10 of a 10-line script has a missing bracket. How many lines run? *(none)*
2. Which structure suits a price list looked up by name? *(dict)*

**Session 2**
1. With `s = "Lalitpur"`, what is `s[-3:]`? *(`pur`)*
2. Write one line that makes `city` upper case and keeps the result. *(`city = city.upper()`)*

**Session 3**
1. What is `"a-b-c".split("-")`? *(`['a', 'b', 'c']`)*
2. What does `print(1, 2, sep="/", end="!")` show? *(`1/2!`)*

**Session 4**
1. Write an f-string that shows `fee = 80000` as `Rs 80,000.00`. *(`f"Rs {fee:,.2f}"`)*
2. In `{name:<15}`, what do `<` and `15` mean?

**Session 5**
1. Correct this: `if day == "Sat" or "Sun":`.
2. Is `bool("0")` True or False? Why? *(True; the string is not empty)*

**Session 6**
1. Which numbers does `range(10, 0, -4)` give? *(10, 6, 2)*
2. In one sentence each: what do `break` and `continue` do?

## Common sticking points
- **A file that hides a standard module.** Do this once on the projector, in an empty folder. Save `email.py` with the single line `print("My email program")`. Then save and run `web.py`:

  ```python
  import urllib.request
  print("ready")
  ```

  It prints `My email program`, then a long traceback that ends with:

  ```text
  ModuleNotFoundError: No module named 'email.parser'; 'email' is not a package
  ```

  `web.py` never mentions `email`. A library module needed it and found the student's file first. With a `random.py` in the folder, `random.randint(1, 6)` in another program fails with an AttributeError in the same way. To repair it, rename the file. If a strange error appears inside Python's own files, ask first: "What are the names of the files in your folder?" Unit 2 (2.14) explains why.
- **Build the f-string in five steps** at `>>>` with `total = 3520`: (1) `"Rs {total}"` (no `f`: the braces print as text); (2) `f"Rs {total}"`; (3) `f"Rs {total:.2f}"`; (4) `f"Rs {total:,.2f}"`; (5) `f"Rs {total:>12,.2f}"` gives `Rs     3,520.00`. Read the last one aloud: "total, right, in 12 places, with commas, 2 decimals".
- **Width feels abstract.** Draw squares on the board, one for each character, and write the text into them. Students see why numbers go to the right.
- **`split()` and `join()` directions.** Say: "split *gives* a list, join *takes* a list." The separator does the joining, so it stands before the dot.
- **"`[5:2]` should work backwards."** Without a negative step, the slice is empty. Walk along the index table with your finger.
- **Lakh commas.** Students will ask for `1,00,000`. The `,` option groups in threes only (1.5). Accept `100,000`.
- **`while` or `for`?** One question decides: "Do I already have the items?" Yes: `for`. No: `while`.

## Assignment idea
**"Canteen bill for a group"** (take-home or lab, 1 week)
Write `group_bill.py`. It keeps asking for an order in the form `item, quantity` until the user types `done`. Prices are in a dictionary. Messy input such as `"  MILK   tea , 2 "` must work. An item that is not on the menu is reported and skipped. At the end it prints an aligned bill with subtotal, 13% VAT and grand total.
- Submit the program, one sample run with a messy line and an unknown item, and a trace table for the first three inputs.
- In 60-100 words: which structure holds the orders, and why?

**Rubric (10 marks):** cleaning with string methods (2); correct loop with `break` and `continue` (2); correct totals (2); aligned output with format specifications (2); trace table (1); reason for the data structure (1).
