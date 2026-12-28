# Unit 1: Python Fundamentals Review — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 1.1 How Python runs a script | 25 min | Easy | thinking lines before a typo still run | Classify the errors in Q14 |
| 1.2 Choosing a data structure | 35 min | Easy | `{}` is a dict, not a set | Compare the four structures (Q8) |
| 1.3a Indexing, slicing, immutability | 30 min | Medium | reading the stop index as included | Slices of a word (Q2) |
| 1.3b String methods | 30 min | Medium | expecting `name.upper()` to change `name` | Five methods with output (Q9) |
| 1.3c split() and join() | 25 min | Medium | `split()` against `split(" ")` | Clean a name, mask a number (Q10) |
| 1.4 Input and output | 35 min | Easy | `input()` always gives a string | Date and loading line with `sep`/`end` |
| 1.5 Output formatting | 60 min | Hard | the order of parts in `{amount:*>12,.2f}` | Aligned mark sheet (Q12) |
| 1.6 Operators | 20 min | Medium | `x == 1 or 2` is always true | Fix the holiday test (Q7) |
| 1.7–1.8 Program flow and indentation | 20 min | Easy | one indent changes how often a line runs | Two programs, two outputs (Q11) |
| 1.9 if, elif, else and match | 20 min | Medium | putting the weakest `elif` test first | Grade marks, strictest test first |
| 1.10 The while loop | 15 min | Easy | forgetting to change the variable | Halve Rs 5,000 below Rs 100 |
| 1.11–1.12 The for loop and range() | 20 min | Easy | `range()` stop is never included | Values of `range(20, 5, -4)` (Q6) |
| 1.13 break, continue, loop else | 25 min | Medium | thinking loop `else` always runs | One program with all three (Q13) |

**Needs from before:** Python I (BT101CO): data types, `input()`/`print()`, operators, decisions and loops, lists, tuples, sets, dictionaries. **Sets up:** Unit 2 (string methods are methods of the `str` class; how a `for` loop gets its items), Unit 3 (catching TypeError, ValueError, IndexError; `strip()` and `split()` on file lines).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.1 How Python runs a script

*25 min · Session 1 · Easy*

::: keyidea
Python compiles the **whole** script to bytecode, then the PVM runs it. A SyntaxError stops everything before line 1; a runtime error stops the program at the bad line.
:::

**Open with.** The canteen wants a neat bill, later a window (Unit 5) and a database (Unit 6). All of it is built from this unit. Then draw Figure 1.2: source → compiler → bytecode → PVM.

**Board example.** Students predict, then you run. `start.py`: line 4 `print("Total:", total` has no closing bracket. Output: only `SyntaxError: '(' was never closed`; even line 2 never prints. `bill_error.py`: line 2 prints `Start of bill`, then line 4 `"Total: Rs " + plates * 180` gives a TypeError and the program stops. Read a traceback's last line first.

**Ask the class.**

1. "Line 10 of a 10-line script has a missing bracket. How many lines run?" → **none**. "Nine" means they think Python runs line by line before checking.
2. "Line 15 is `print(10 / 0)`. Which lines run?" → **lines 1 to 14, then ZeroDivisionError**. If they say none, they have mixed up grammar errors and runtime errors.
3. "Two features of Python that suit a course with GUIs and databases?" → **large standard library (`tkinter`, `sqlite3`), readable syntax, dynamic typing** (any two).

::: misconception
"Python is interpreted, so a typo on line 50 lets lines 1 to 49 run." True only for runtime errors. Put both scripts side by side and ask which one printed `Start of bill`.
:::

**Also today: file names.** Never save a script as `email.py`, `trace.py`, `random.py`, `string.py` or `calendar.py`. Demo from the guide: an `email.py` in the folder makes `import urllib.request` in `web.py` fail with `'email' is not a package`. Repair: rename the file.

**Check before moving on.** "A script has `if x > 3` with no colon on line 15. How many lines run?" (none; it is a SyntaxError)

**Assign.**

- **Easy:** 1.1 "Check yourself" 1 and 2.
- **Core:** Practice Q14 part (a): find every error in `mess_bill.py` and say whether Python reports it before or while running. *Rubric: four errors found (1 each), before/while correct (2), cause explained (2).*
- **Stretch:** Explain why, in Q14, the user is not even asked for a name.

**Use.** Notes 1.1, Figure 1.2 · Exam: Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2 Choosing a data structure

*35 min · Session 1 · Easy*

::: keyidea
Choose the structure by the question you will ask: "which position?" (list or tuple), "is it there?" (set), "what goes with this key?" (dict). Use a tuple when the data must not change.
:::

**Open with.** A canteen stores a menu of prices, one customer's order and the students who ordered today. Should all three be stored the same way? Pairs fill the list/tuple/set/dict table from memory, then compare with the notes.

**Board example.** The canteen order: menu → **dict**; one order, maybe two teas → **list**; location (lat, long) → **tuple**; students who ordered today → **set**. Run `order.py`: `menu[item]` for `["chicken momo", "milk tea", "milk tea"]` gives `Total: Rs 250` (180 + 35 + 35). A set would keep one tea and the bill would be wrong. Show `{12, 5, 12, 7}` → `{12, 5, 7}`, and `point[0] = 28.0` on a tuple → TypeError.

**Ask the class.**

1. "Seven days of the week, in order, never changing?" → **tuple**. "List" works but misses that the data must not change.
2. "`len({3, 3, 4, 4, 4})`?" → **2**. If they say 5, they forgot a set removes duplicates.
3. "`type({})`?" → **`dict`**. "set" is the trap; an empty set is `set()`.

::: misconception
"`{}` makes an empty set." It is a dict. In the same way `(5)` is just the int 5; a one-item tuple needs a comma: `(5,)`. Type both at `>>>` with `type()`.
:::

**Check before moving on.** "Which structure suits a price list looked up by name?" (dict)

**Assign.**

- **Easy:** The library "Your turn": ISBNs borrowed today, each once, and fixed opening hours `("09:00", "17:00")`. (set; tuple)
- **Core:** Practice Q8: compare list, tuple, set and dict under four criteria with an example of each. *Rubric (5): definitions with literals (2), order (½), mutability (1), duplicates (1), access (½).*
- **Stretch:** 1.2 "Check yourself" 3: what goes wrong if you store a customer's order in a set? Show it with `order.py`.

**Use.** Notes 1.2, comparison table, Figure 1.1 · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3a Indexing, slicing, immutability

*30 min · Session 2 (lab) · Medium*

::: keyidea
A string is an immutable sequence. `s[start:stop:step]` makes a **new** string from `start` up to, **not including**, `stop`. You cannot change a character in place.
:::

**Open with.** Put the index table for `Pokhara` on the board: 0 to 6 on top, -7 to -1 below. Students type each slice at `>>>`, but predict it first.

**Board example.** `city[0:4]` → `'Pokh'`; `city[:4], city[4:]` → `('Pokh', 'ara')`; `city[::2]` → `'Pkaa'`; `city[::-1]` → `'arahkoP'`; `city[2:100]` → `'khara'` (no error); `city[7]` → IndexError. Then `city = "pokhara"; city[0] = "P"` → `TypeError: 'str' object does not support item assignment`. Repair: `city = "P" + city[1:]`. Also `+` joins, `*` repeats, `in` tests a substring.

**Ask the class.**

1. "`s = "Kathmandu"`: the slice for `"mandu"`, two ways?" → **`s[4:]` and `s[-5:]`**. Wrong ones usually stop at index 8 and lose the last letter.
2. "`s = "Lalitpur"`: what is `s[-3:]`?" → **`pur`**. If they get `pu`, they think a missing stop excludes the last character.
3. "`city[5:2]`?" → **an empty string**. "`'arh'`" means they expect a slice to walk backwards without a negative step.

::: misconception
"`[5:2]` should work backwards." Without a negative step the slice is empty. Walk along the index table with your finger: start at 5, move right, you are already past 2.
:::

**Check before moving on.** "Why does `city[2:100]` work but `city[7]` fail?" (a slice past the end gives no error; a single index does)

**Assign.**

- **Easy:** Practice Q1 (immutable, with one example).
- **Core:** Practice Q2: with `s = "Biratnagar"`, give `s[2:5]`, `s[-3:]`, `s[::3]` and `s[::-1][:3]`. *Rubric: ½ each.* (`rat`, `gar`, `Baar`, `rag`)
- **Stretch:** Write three different slices of `"Biratnagar"` that each give `"nagar"`, and one that gives it reversed.

**Use.** Notes 1.3 (Indexing and slicing; Strings are immutable) · Exam: Q1, Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3b String methods

*30 min · Session 2 (lab) · Medium*

::: keyidea
A method is a function called with a dot. Every string method **returns a new string** and leaves the original alone. To keep the result, assign it: `name = name.upper()`.
:::

**Open with.** A student types `"  sita KUMARI   sharma "`. The college wants clean text. Run `name.strip()`, then `name.strip().title()` (method chaining: `title()` works on what `strip()` returned).

**Board example.** At `>>>`, one group at a time. Case: `"Milk Tea".swapcase()` → `'mILK tEA'`. Cleaning: `"Rs 1,250".replace(",", "")` → `'Rs 1250'`. Searching: `"chowmein".find("x")` → `-1`, `"chowmein".index("x")` → ValueError. Testing: `"20.5".isdigit()` → `False`. Each pair then explains one row of the methods table to the class.

**Ask the class.**

1. ConcepTest 1: `name = "  sita "`, then `name.strip().upper()`, then `print(f"[{name}]")`. → **`[  sita ]`**. `[SITA]` means they believe methods change the string; "an error" means they think an unstored result is an error (Python throws it away).
2. "The email may have no `@`. `find()` or `index()`?" → **`find()`**: it returns -1, which you can test with `if`. `index()` would raise a ValueError.
3. "`"20.5".isdigit()`?" → **False**. The dot is not a digit; "True" means they read it as "is a number".

::: misconception
"`name.upper()` changes `name`." Show `name.upper()` then `name` again at `>>>`: still `'sita'`. Then `name = name.upper()`. Say "the method hands you a new string; catch it or lose it."
:::

**Your turn (7 min, pairs).** The notes' task: mask `"9841234567"` as `98******67`. (`phone[:2] + "*" * 6 + phone[-2:]`)

**Check before moving on.** "One line that makes `city` upper case and keeps the result." (`city = city.upper()`)

**Assign.**

- **Easy:** Practice Q3 (`find()` against `index()`).
- **Core:** Practice Q9: five string methods, each with an example and its output. *Rubric (5): description ½ and example with output ½, per method.*
- **Stretch:** Turn `"  Rs 1,250  "` into the int `1250` with one chained expression.

**Use.** Notes 1.3 (String methods, methods table) · Exam: Q3, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3c split() and join()

*25 min · Session 3 (lab) · Medium*

::: keyidea
`split()` **gives** a list of strings; `sep.join(list)` **takes** a list and rebuilds one string. They reverse each other. `join()` is called on the separator, and every item must be a string.
:::

**Open with.** Draw Figure 1.3: `'2026-12-15'` → `split('-')` → `['2026', '12', '15']` → `'/'.join(...)` → `'2026/12/15'`.

**Board example.** `"ram  hari".split()` → `['ram', 'hari']`, but `"ram  hari".split(" ")` → `['ram', '', 'hari']`. `"-".join([1, 2])` → TypeError. Then type and run `make_email.py`: `parts = raw.split()`, `" ".join(parts).title()` gives `Sita Kumari Sharma`, `(parts[0] + "." + parts[-1]).lower()` gives `sita.sharma`, `parts[0][0]` is the first letter of the first word. Students rerun it with their own name, including a middle name.

**Ask the class.**

1. "`"a-b-c".split("-")`?" → **`['a', 'b', 'c']`**. A single string back means they confused `split` and `join`.
2. "Why does `"a,b,,c".split(",")` give four items?" → **three commas, so four pieces; one is `""`**. If they say three, they think `split(",")` skips empty pieces like `split()` does.
3. "Why `parts[-1]` for the last name, not `parts[2]`?" → **it works however many middle names there are**.

::: misconception
"`strip()` cleans the whole name." It removes spaces only at the ends; `"sita KUMARI   sharma"` keeps the inner gap. Use `" ".join(name.split())` to make every gap one space.
:::

**Check before moving on.** "Write the expression that turns `['2026', '12', '15']` into `2026/12/15`." (`"/".join(...)`)

**Assign.**

- **Easy:** 1.3 "Check yourself" 2, in writing.
- **Core:** Practice Q10 (`id_card.py`): read a messy name and a mobile number; print the clean name, the initials and the masked number. Start in pairs, finish at home. *Rubric (5): reads inputs (1), `split`/`join`/`title` (1), initials (1), masking by slicing (1), sample run (1).*
- **Stretch:** Make the mask work for any length, using `len(phone) - 4` stars.

**Use.** Notes 1.3 (split and join), Figure 1.3, `make_email.py` · Exam: Q9, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.4 Input and output

*35 min · Session 3 (lab) · Easy*

::: keyidea
`input()` **always** returns a string, so convert before you calculate. `print()` puts `sep` between its values (a space by default) and `end` after the last one (a newline by default).
:::

**Open with.** Figure 1.4: keyboard → `input` → `str` → `int`/`float` → calculate → `print` → screen. Type `input("Age: ") + 1` live: `TypeError: can only concatenate str (not "int") to str`.

**Board example.** Students predict `sep_end.py` line by line: `print(2026, 12, 15, sep="-")` → `2026-12-15`; `print("A", "B", "C", sep="")` → `ABC`; three prints with `end=""` then `print(" done")` → `Loading.. done`. Then `rect.py`: `length, width = input(...).split()`, `float()` on each piece; `4.5 3` gives `Area: 13.5 square metres`.

**Ask the class.**

1. "`print("x", "y", sep="", end="!")` then `print("z")`?" → **`xy!z`**. `x y!` means they forgot `sep`; `xy!` on its own line means they forgot that `end` replaced the newline.
2. "A user types `4 5 6` at `a, b = input().split()`?" → **ValueError: too many values to unpack**. Three strings, two names.
3. "Why does `print("Total: Rs", 540)` work but `print("Total: Rs " + 540)` fail?" → **commas let `print()` turn each value into text; `+` must join a str and an int first**.

::: misconception
"`input()` gives a number when the user types a number." Write `int(input("Age: ")) + 1` next to the failing line and ask what changed.
:::

**Check before moving on.** "What does `print(1, 2, sep="/", end="!")` show?" (`1/2!`)

**Assign.**

- **Easy:** 1.4 "Check yourself" 3.
- **Core:** The "Your turn": print `15/12/2026` from `day, month, year = 15, 12, 2026` with one `print()`, then `Loading...` on one line with two `print()` calls. *Rubric: correct `sep` (2), correct `end` (2), exact output (1).*
- **Stretch:** Practice Q14 part (b): correct the mess bill so it converts `days` with `int()` and prints `Bill for RAM: Rs 3,780.00` for 28 days.

**Use.** Notes 1.4, Figure 1.4, `sep_end.py`, `rect.py` · Exam: Q10, Q12, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5 Output formatting

*60 min · Session 4 (lab) · Hard*

::: keyidea
After a colon in `{}`, a format specification `[fill][align][width][,][.precision][type]` controls how a value looks. Every part is optional; the **order is fixed**. f-strings and `str.format()` share it.
:::

**Open with.** Build one f-string in five steps with `total = 3520`: `"Rs {total}"` (no `f`: braces print as text) → `f"Rs {total}"` → `:.2f` → `:,.2f` → `:>12,.2f` gives `Rs     3,520.00`. Read it aloud: "total, right, in 12 places, with commas, 2 decimals". Show each part on the interactive page.

**Board example.** Figure 1.5: `{amount:*>12,.2f}` with 3520 → `****3,520.00`. Draw squares for width. Plan `canteen_bill.py` first: 18 + 4 + 8 + 10 = 40; text `<`, numbers `>`; totals label 30. Run it: Total 3,520.00, VAT 13% 457.60, Grand total 3,977.60.

**Ask the class.**

1. ConcepTest 2: `f"[{'Kathmandu':5}]"` → **`[Kathmandu]`**. `[Kathm]`: they think width cuts; it is a minimum. `[     Kathmandu]`: they think 5 means "add 5 spaces".
2. "`f"[{'Ram':>6}][{7:<3}]"`?" → **`[   Ram][7  ]`**. Wrong spacing shows they count the width as padding.
3. "`f"{2.678:.2f}"`?" → **`'2.68'`**: `.2f` rounds, it does not cut.

::: misconception
"I want `1,00,000`." The `,` option groups in threes only: `f"{100000:,}"` gives `100,000`. Accept it.
:::

**In-class activity (16 min, pairs at one PC).** "From messy to neat": turn `["  sita KUMARI ,78", "RAM  thapa,64.5", " gita rai ,  91 "]` into `Sita Kumari      78.0` lines, widths 15 left and 6 right. Watch for `strip()` alone (double space stays) and formatting `marks` before `float()` (ValueError).

**Check before moving on.** "An f-string that shows `fee = 80000` as `Rs 80,000.00`." (`f"Rs {fee:,.2f}"`)

**Assign.**

- **Easy:** Practice Q4; the mark-lines "Your turn" (`{subject:<10}{mark:>6.1f}`, then `.2%`).
- **Core:** Practice Q12: explain `sep`/`end`, f-strings, format specifications and `str.format()`, and print an aligned mark sheet with total and percentage. *Rubric (10): `sep`/`end` (2), f-strings (1), specification parts (3), `str.format()` (1), mark sheet (3).*
- **Stretch:** Predict 1234567.891 with `*>12,.2f`, then with width 15; check on the interactive page.

**Use.** Notes 1.5, Figure 1.5, three-ways table · Interactive: Format specification builder · Exam: Q4, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.6 Operators

*20 min · Session 5 · Medium*

::: keyidea
Precedence goes arithmetic, then comparisons, then `not`, `and`, `or`. `and`/`or` short-circuit and return an operand. Add brackets whenever a reader might hesitate.
:::

**Open with.** Fifty momos shared by 7 friends: `50 // 7` is 7 each, `50 % 7` is 1 left, `divmod(50, 7)` gives `(7, 1)`. A scholarship needs 80% marks *and* 90% attendance, *or* a quota seat: one expression.

**Board example.** Figure 1.6 with marks 85, attendance 88, no quota: `True and False` → False, `or False` → False. With a quota seat: True. Then quick recall at `>>>`: `-7 // 2, -7 % 2` → `(-4, 1)` (floor rounds *down*); `2 ** 3 ** 2` → `512` (right to left); `"" or "Guest"` → `'Guest'`. `is` only with `None`; `==` compares values.

**Ask the class.**

1. ConcepTest 3: `choice = 5`, `if choice == 1 or 2: print("Momo")`, `else: print("Tea")`. → **`Momo`**. `Tea`: they read it as English. SyntaxError: they think Python refuses it; the grammar is correct.
2. "`17 // 5 * 2 + 17 % 5`?" → **8** (3 × 2 = 6; 6 + 2). Another answer means they did `+` too early or `*` before `//`.
3. "Why `x is None` but not `a is b` for two numbers?" → **one `None` object exists; two equal numbers may be different objects**.

::: misconception
"`choice == 1 or 2` checks for 1 or 2." Python reads `(choice == 1) or 2`, which gives `2`, a true value. Show `choice == 1 or 2` → `2` at `>>>`, then write `choice in (1, 2)`.
:::

**Check before moving on.** "Correct this: `if day == "Sat" or "Sun":`." (`if day in ("Sat", "Sun"):`)

**Assign.**

- **Easy:** 1.6 "Check yourself" 3: what does `"" or "Anonymous"` give, and why is it useful for a typed name?
- **Core:** Practice Q7: explain why the holiday test runs for every day, and correct it. *Rubric (2): reason (1), correction (1).*
- **Stretch:** Trace `marks >= 80 and attendance >= 90 or quota` for three students of your own, drawing a Figure 1.6 for each.

**Use.** Notes 1.6, Figure 1.6, operator table, `operators_demo.py` · Exam: Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.7–1.8 Program flow and indentation

*20 min · Session 5 · Easy (merged: two short review topics, 16 minutes in the session plan)*

::: keyidea
Every program is built from **sequence, selection, repetition**. In Python, indentation is grammar: a colon opens a block, every line of the block has the same indentation, and the first less-indented line ends it.
:::

**Open with.** Two scripts have the same lines; one prints `done` once, the other three times. The difference is four spaces. Draw Figure 1.7 (the three structures).

**Board example.** Trace `trace_even.py` (`for n in [4, 7, 2]`, add evens): total 0 → 4 → 4 → 6; `total += n` ran twice and was skipped once. Then predict `indent_a.py` (both prints inside the loop: 6 lines) against `indent_b.py` (`print("done")` at level 0: `momo` ×3, then `done`). Show `result.py`: an extra indent gives `IndentationError: unexpected indent`, and no line runs.

**Ask the class.**

1. "`print()` then `input()`; `if`; `for`: which structure each?" → **sequence, selection, repetition**.
2. "In `trace_even.py`, how many times is `n % 2 == 0` tested?" → **three**. "Two" means they counted only the true tests.
3. "The line after `if marks >= 40:` is not indented. What happens?" → **IndentationError, a SyntaxError, so no line runs**.

::: misconception
"Mixing tabs and spaces is fine if it looks straight." Python counts characters, not looks: TabError. Set the editor to insert 4 spaces for Tab (PEP 8).
:::

**Check before moving on.** "In `indent_b.py`, how do you make `done` print after every `momo`?" (indent it 4 spaces)

**Assign.**

- **Easy:** The `halving.py` "Your turn": trace table and output. (`4 0.625`)
- **Core:** Practice Q11: the rules of indentation, plus two programs that differ only in indentation, with outputs. *Rubric (5): blocks (1), rules (2), two programs (1), explanation (1).*
- **Stretch:** Explain why the "Well done" line in `result.py` fails with 6 spaces but works with 4.

**Use.** Notes 1.7, 1.8, Figure 1.7 · Exam: Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.9 if, elif, else and match

*20 min · Session 5 · Medium*

::: keyidea
An `if`/`elif`/`else` chain runs **only the first** block whose condition is true, so order the tests carefully. `match` (Python 3.10+) compares one value with fixed patterns.
:::

**Open with.** A Kathmandu courier: one rate up to 1 kg, another up to 5 kg, a third above. The program must take exactly one path. Draw Figure 1.8. Check `python --version` on a lab PC before class: `match` needs 3.10.

**Board example.** `courier.py`: reject `weight <= 0` first, then `<= 1` (Rs 100), `<= 5` (100 + 40 per kg over 1), else 260 + 30 per kg over 5. 3.5 kg → Rs 200.00; 8 kg → Rs 350.00. Truth values: `bool("")`, `bool("0")`, `bool(0)`, `bool([])`, `bool(None)` → `(False, True, False, False, False)`. Then `menu.py`: `case "2" | "3":`, `case _:`.

**Ask the class.**

1. "Courier charge for 1 kg and for 5 kg?" → **Rs 100.00; Rs 260.00** (100 + 4 × 40). Wrong totals usually come from taking the third branch at exactly 5 kg.
2. "Is `bool("0")` True or False?" → **True**: the string is not empty. "False" means they confuse `"0"` with `0`.
3. "Rewrite as one line: `if age >= 18: status = "adult"` / `else: status = "minor"`." → **`status = "adult" if age >= 18 else "minor"`**.

::: misconception
"The order of `elif` tests does not matter." With `if marks >= 40:` first, a student with 95 gets only "Pass". Run it both ways with 95 so they see it.
:::

**Check before moving on.** "Why does `if "0":` run its block?" (every non-empty string counts as true)

**Assign.**

- **Easy:** The grade "Your turn": 80+ Distinction, 60+ First division, 40+ Pass, else Fail; test 95, 72, 45, 30.
- **Core:** Rewrite the grade program with the tests in the wrong order, show the wrong output, and explain it in two sentences. *Rubric: wrong-order program runs (2), output shown (1), explanation (2).*
- **Stretch:** Practice Q14 part (b) in one line for the discount: `discount = 0.1 if days > 25 else 0`, with a sample run.

**Use.** Notes 1.9, Figure 1.8, three-ways table, `courier.py`, `menu.py` · Exam: Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.10 The while loop

*15 min · Session 6 (lab) · Easy*

::: keyidea
Use `while` when you do not know how many passes you need. Set the variable **before** the loop, test it at the **top**, change it **inside** the body.
:::

**Open with.** Your fee is Rs 80,000 and, suppose, rises 8% a year. When does it pass Rs 100,000? You cannot know the number of years in advance. Draw Figure 1.9.

**Board example.** Run `fee_growth.py`: `while fee <= 100000:` add a year, `fee = fee * 1.08`, print. Year 1 Rs 86,400.00; Year 2 Rs 93,312.00; Year 3 Rs 100,776.96; "passes after 3 years". Point out that the Year 3 line still printed after the fee passed 100,000: the test happens only at the top.

**Ask the class.**

1. "What is wrong with `n = 5` / `while n > 0: print(n)`?" → **`n` never changes: an infinite loop; add `n -= 1`**. Show Ctrl+C.
2. "`while x < 10:` with `x` starting at 10: how many passes?" → **zero**. "One" means they think the body runs before the test.
3. "Delete `fee = fee * 1.08`. What happens?" → **infinite loop, fee stuck at Rs 80,000.00**.

::: misconception
"A `while` loop stops the moment its condition becomes false." It is tested only at the top of each pass. Trace Year 3 on the board: the fee crosses 100,000 mid-pass and the `print` still runs.
:::

**Check before moving on.** "`while` or `for` to keep asking for a password until it is right?" (`while`: you do not know how many tries)

**Assign.**

- **Easy:** 1.10 "Check yourself" 1 to 3.
- **Core:** The "Your turn": how many times can Rs 5,000 be halved before it is below Rs 100? Write the loop and give the answer. *Rubric: variables set before (1), correct condition (1), change inside the body (1), answer 6 (1).*
- **Stretch:** Practice Q14 part (c): keep asking for `days` until it is from 0 to 31.

**Use.** Notes 1.10, Figure 1.9, `fee_growth.py` · Exam: Q13, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.11–1.12 The for loop and range()

*20 min · Session 6 (lab) · Easy (merged: `range()` is the 7-minute table that feeds the `for` loop)*

::: keyidea
A `for` loop visits every item of an iterable once. `range(start, stop, step)` gives whole numbers up to, **not including**, `stop`; a negative step counts down.
:::

**Open with.** Ask: "Do I already have the items?" Yes: `for`. No: `while`. Draw Figure 1.10.

**Board example.** Run `report.py`: `for subject, mark in marks.items():` gives total 286, average 71.50, best English (85); the running best starts at -1. Show `enumerate(["Ram", "Sita", "Hari"], start=1)`. Then the `range()` table: `range(5)` → 0–4; `range(2, 11, 3)` → 2 5 8; `range(10, 0, -3)` → 10 7 4 1; `range(10, 1)` → empty. `range(0, 1, 0.1)` → TypeError. `range(5)` prints as `range(0, 5)`: it is lazy.

**Ask the class.**

1. "Which numbers does `range(10, 0, -4)` give?" → **10, 6, 2**. Including 0 means they forgot the stop is excluded.
2. "How many numbers in `range(3, 30, 4)`?" → **seven** (last is 27). Check: 3 + 6 × 4 = 27.
3. "`for ch in "momo":` how many passes, and `ch` last?" → **four; `"o"`**.

::: misconception
"Changing the loop variable changes the list." After `for m in marks: m = m + 5` the list is unchanged. Also "`range(10, 1)` counts down": it is empty; use `range(10, 0, -1)`.
:::

**Check before moving on.** "The `range()` call for 5, 10, …, 50?" (`range(5, 51, 5)`)

**Assign.**

- **Easy:** Practice Q6 (`range(20, 5, -4)`).
- **Core:** The prices "Your turn": print the items above Rs 100 and their total. Then the even-years "Your turn": 2026 down to 2016 on one line. *Rubric: `.items()` loop (1), condition and total (2), correct `range()` stop (1), `end=" "` (1).*
- **Stretch:** 1.12 "Check yourself" 3: why does `range(0, 1, 0.1)` fail, and how do you get 0.0 to 0.9?

**Use.** Notes 1.11, 1.12, Figure 1.10, `range()` table, `report.py`, `multiples.py` · Exam: Q6, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.13 break, continue, loop else

*25 min · Session 6 (lab) · Medium*

::: keyidea
`break` leaves the innermost loop at once and skips its `else`. `continue` skips only the rest of the current pass. A loop's `else` runs only if the loop ended normally.
:::

**Open with.** An ATM gives three PIN tries but stops asking once you are right; a class average must skip absent students. Draw Figure 1.11.

**Board example.** Run `atm_pin.py` both ways: right on try 2 → `break`, `else` skipped; three wrong → loop ends normally, `else` prints `Card blocked.` Then `class_average.py`: `continue` skips the `-1` marks; `Present: 4, average: 77.75`. Nested loops: `break` at `col == 3` leaves only the inner loop, so six lines.

**Ask the class.**

1. ConcepTest 4: `for n in [3, 8, 5]`: break on even, else print `n`; loop `else` prints `done`. → **`3` only**. `3` and `5`: they confuse `break` with `continue`. `3` and `done`: they think `else` always runs.
2. "Correct PIN on the third try?" → **two `Wrong PIN.` lines, then `PIN correct. Welcome!`; no block**.
3. "In the nested example, why six lines, not two?" → **`break` leaves only the inner loop; the outer loop runs 3 times × 2 lines**.

::: misconception
"`break` inside an `if` leaves the `if`." It leaves the loop around the `if`. Outside any loop it is `SyntaxError: 'break' outside loop`.
:::

**Exam preview (5 min, pairs).** Practice Q14 (the mess bill). Pairs find the first error only (the unindented `discount = 0.1`, reported before anything runs).

**Check before moving on.** "In one sentence each: what do `break` and `continue` do?"

**Assign.**

- **Easy:** Practice Q5; 1.13 "Check yourself" 2 (`class_average.py` without `continue`).
- **Core:** Practice Q13: explain `while`, `for` and `range()` with flowcharts, then `break`, `continue` and loop `else`, with one program using all three. *Rubric (10): while (2), for (2), range (2), break/continue/else (2), program and output (2).*
- **Stretch:** The unit assignment "Canteen bill for a group": `group_bill.py` reads `item, quantity` until `done`, skips unknown items, prints an aligned bill with 13% VAT. *Rubric (10): cleaning (2), loop with `break`/`continue` (2), totals (2), alignment (2), trace table (1), structure reason (1).*

**Use.** Notes 1.13, Figure 1.11, `atm_pin.py`, `class_average.py` · Exam: Q5, Q13, Q14.
