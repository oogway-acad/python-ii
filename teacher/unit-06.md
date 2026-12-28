# Unit 6: Python SQL Database Access — Teacher Guide

## At a glance
**Hours:** 5 (five 60-minute sessions). Sessions 2 to 5 need the computer lab. If you have only two lab hours, use them for Sessions 3 and 4.

**Learning objectives**
1. Explain what a relational database is and when to use one instead of a text file.
2. Check `sqlite3`, and describe what changes for MySQL.
3. Connect, run SQL through a cursor and close the connection.
4. Create a table with types and constraints.
5. Insert, read, update and delete rows with `?` placeholders; explain SQL injection.
6. Use commit and rollback so that related changes succeed or fail together.
7. Choose the right `sqlite3` exception.

**Hardest ideas**
- **Nothing is saved until `commit()`.** The program shows the new value, so it *looks* saved (6.6, "Forgetting to commit").
- **"No row matched" is not an error.** SQL gives no exception, so the program must test `rowcount` or `None` (6.5, 6.7 "Check yourself" Q3).
- **A placeholder is not a short way to write an f-string.** The value never becomes part of the SQL (6.5, Figure 6.5).

**Rule for every lab: run `make_canteen.py` (6.5) before each example, session or exercise that uses `canteen.db`.** Write this on the board and leave it there. The examples change the file, so without a fresh one the outputs do not match the notes. These programs use it: `read_items.py`, `change_items.py`, `forgot.py`, `db_errors.py`, `add_item.py`, `restock.py`, `set_price.py` and the `>>>` session on the forgotten `WHERE`. Two examples of what students will see if they forget:
- `change_items.py` a second time prints `Deleted: 0` for Samosa, and the stock of momo is 14, not 17.
- `db_errors.py` after `change_items.py` prints four errors, not five, because Samosa is no longer there to repeat.

**MySQL was never run.** `mysql_items.py` and the MySQL column in 6.2 follow the official documentation, but nobody tested them against a server. Teach them from the page. If you want to show MySQL live, test everything first on your own PC: server, user, database, an `items` table with rows, the connector, then the program. Do not plan the installation as a class activity.

**Not covered:** joins, foreign keys, and `COUNT`/`SUM`. Do not put them in a test. If a student asks, give one sentence: "A join reads two related tables together; you will meet it in a database course." To count or add in this unit, use Python: `len(cur.fetchall())` or a loop.

**Language tip:** keep these on the board. *Row = one thing.* *Column = one fact.* *Constraint = a rule.* *Commit = save for ever.* *Roll back = cancel.*

## Session plan

### Session 1 (60 min): Databases, installation, first connection (6.1, 6.2, 6.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-6 | Retrieval starter: the 3 "Check yourself" questions; Q1 (`("tea",)`) matters most | Before you start |
| 6-10 | Hook: the canteen app forgets every bill; the owner's three requests | The big picture |
| 10-20 | The `items` table; Figure 6.2; pairs answer 6.1 "Check yourself" Q2 | 6.1 |
| 20-25 | Everyone runs `check_sqlite.py` (or you show it) | 6.2 |
| 25-32 | Read `mysql_items.py` together and find the changes. Do not run it | 6.2 |
| 32-44 | `first_db.py` line by line with Figure 6.3. Ask: "Why `(5,)` and not `5`?" | 6.3 |
| 44-49 | ConcepTest 1: vote, pair discussion, re-vote | 6.3 misconception |
| 49-55 | "Your turn": `area.py` | 6.3 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): Tables with rules, first rows (6.4, 6.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.3 "Check yourself" Q2 and Q3 | 6.3 |
| 5-19 | Constraint table and Figure 6.4; `rules.py`: students predict "Added" or "Refused" for each of the four rows | 6.4 |
| 19-34 | "Your turn": the `students` table | 6.4 |
| 34-38 | An `INTEGER` column accepts `"abc"`: the misconception box, and money as `INTEGER` | 6.4 |
| 38-50 | `make_canteen.py`: one `?` for each value, `lastrowid`, `executemany()`. Run it twice: the result is the same | 6.5, INSERT |
| 50-55 | Vote with fingers: 6.4 "Check yourself" Q2, parts (a) to (c) | 6.4 |
| 55-60 | Exit ticket, Session 2 | |

### Session 3 (60 min, lab): Reading, and SQL injection (6.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.4 "Check yourself" Q3. Meanwhile everyone runs `make_canteen.py` | 6.4 |
| 5-18 | The four parts of a query; `read_items.py`. Ask before running: "What does Pizza give?" | 6.5, READ |
| 18-23 | ConcepTest 2 | 6.5 |
| 23-35 | Pairs change `read_items.py` for three questions: items under Rs 100, cheapest first; stock below 20 (Practice Q3); the price of Chowmein | 6.5, Q3 |
| 35-50 | `injection.py`. Show the printed SQL line of the attack and mark the quotes on the board; Figure 6.5 | 6.5, Why placeholders? |
| 50-55 | 6.5 "Check yourself" Q3 in pairs. Say clearly: attack only your own practice database | 6.5 |
| 55-60 | Exit ticket, Session 3. Homework: the `restock.py` "Your turn" | |

### Session 4 (60 min, lab): Changing data, commit and rollback (6.5, 6.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.5 "Check yourself" Q1. Run `make_canteen.py` | 6.5 |
| 5-16 | `change_items.py`. Run `make_canteen.py` again, then type the forgotten `WHERE` session | 6.5, UPDATE and DELETE |
| 16-21 | ConcepTest 3 | 6.5 |
| 21-27 | `make_canteen.py`, then `forgot.py`; Figure 6.6 | 6.6 |
| 27-37 | `transfer.py`: cover the output and predict the three calls; then the version without rollback on the interactive page "Commit and rollback" | 6.6 |
| 37-55 | In-class activity: "The power cut" (see below) | 6.6 |
| 55-60 | Exit ticket, Session 4. Homework: the `fee_pay.py` "Your turn" | |

### Session 5 (60 min, lab): with conn, errors and unit review (6.6, 6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.6 "Check yourself" Q1 | 6.6 |
| 5-12 | `with_conn.py` and the table of three `with` forms | 6.6 |
| 12-17 | ConcepTest 4 | 6.6 |
| 17-27 | `make_canteen.py`, then `db_errors.py`: match five mistakes to three exceptions; Figure 6.7 | 6.7 |
| 27-38 | `make_canteen.py`, then `add_item.py`: what is the job of each `with`? Why is `IntegrityError` first? | 6.7 |
| 38-52 | Pairs: Practice Q14 (a), the friend's `fines_buggy.py`. Find the two reported faults and three more | Q14 |
| 52-55 | Set the assignment; point to the marking points of Q8 and Q13 for exam revision | Q8, Q13 |
| 55-60 | Exit ticket, Session 5 | |

If you run late, cut the MySQL reading in Session 1 to three minutes and give `with_conn.py` as homework. Do not cut `injection.py` or the activity in Session 4.

## ConcepTests
All outputs checked on Python 3.12. Run `make_canteen.py` before ConcepTests 2 and 3.

**ConcepTest 1.** The folder has `canteen.db` with the table `items`. What happens?
```python
conn = sqlite3.connect("canten.db")      # a typing mistake
print("Connected")
conn.execute("SELECT * FROM items")
print("Done")
```
A. An error on line 1; nothing is printed  B. `Connected`, then an error  C. `Connected`, `Done`  D. `Connected`, `Done`, and `canteen.db` is opened
**Answer: B** (`no such table: items`). A: thinks `connect()` checks that the file exists, as `open()` with `"r"` does. C: thinks an empty database simply gives no rows. D: thinks SQLite looks for a similar name. Delete the new `canten.db` afterwards.

**ConcepTest 2.** `items` has four rows, with ids 1 to 4. What is printed?
```python
cur.execute("SELECT id FROM items ORDER BY id")
print(cur.fetchone())
print(len(cur.fetchall()))
```
A. `1` and `4`  B. `(1,)` and `4`  C. `(1,)` and `3`  D. `1` and `3`
**Answer: C.** A and D: forget that a row is always a tuple. A and B: think `fetchall()` starts again from the first row; it gives only the rows that are left.

**ConcepTest 3.** There is no Pizza in the table. What is printed?
```python
try:
    cur.execute("UPDATE items SET price = ? WHERE name = ?", (50, "Pizza"))
    print("Changed")
except sqlite3.Error:
    print("Not found")
print(cur.rowcount)
```
A. `Changed`, `1`  B. `Changed`, `0`  C. `Not found`, `0`  D. `Changed`, `4`
**Answer: B.** A: thinks `UPDATE` adds the missing row. C: thinks "no match" raises an exception. D: thinks that without a match every row is changed.

**ConcepTest 4.** What does the last line print?
```python
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE t (n INTEGER UNIQUE)")
with conn:
    conn.execute("INSERT INTO t VALUES (1)")
try:
    with conn:
        conn.execute("INSERT INTO t VALUES (2)")
        conn.execute("INSERT INTO t VALUES (1)")
except sqlite3.IntegrityError:
    print("error")
print(conn.execute("SELECT n FROM t").fetchall())
```
A. `[(1,), (2,)]`  B. `[(1,)]`  C. `[]`  D. An exception, because the connection is closed
**Answer: B.** A: thinks only the failed statement is cancelled. C: thinks rollback also cancels work that was committed earlier. D: thinks `with conn:` closes the connection.

## In-class activity
**"The power cut"** (18 min, Session 4, groups of four)

Sita has Rs 2000 and Ram has Rs 300. Sita sends Rs 500. Two programmers wrote two plans:

| Step | Plan A | Plan B |
|---|---|---|
| 1 | take 500 from Sita | take 500 from Sita |
| 2 | give 500 to Ram | commit |
| 3 | commit | give 500 to Ram |
| 4 | | commit |

1. **Predict (7 min).** The electricity may fail before step 1 or after any step. On paper, each group writes what the *file* holds after each cut: Sita, Ram and the total. Plan A has four cases and Plan B has five.
2. **Run (5 min).** Give the program below and compare.
3. **Discuss (6 min).** Which lines are wrong? What is the rule for the place of `commit()`?

```python
# power_cut.py - stop a transfer after some steps, then look again
import sqlite3

TAKE, GIVE, COMMIT = (-500, "Sita"), (500, "Ram"), "commit"
plans = {"A": [TAKE, GIVE, COMMIT],
         "B": [TAKE, COMMIT, GIVE, COMMIT]}

for plan, steps in plans.items():
    for stop in range(len(steps) + 1):
        conn = sqlite3.connect("bank.db")
        conn.execute("DROP TABLE IF EXISTS accounts")
        conn.execute("CREATE TABLE accounts (name TEXT, balance INTEGER)")
        conn.executemany("INSERT INTO accounts VALUES (?, ?)",
                         [("Sita", 2000), ("Ram", 300)])
        conn.commit()
        for step in steps[:stop]:
            if step == COMMIT:
                conn.commit()
            else:
                conn.execute("UPDATE accounts SET balance = balance + ? "
                             "WHERE name = ?", step)
        conn.close()                     # the "power cut"

        conn = sqlite3.connect("bank.db")
        rows = conn.execute("SELECT balance FROM accounts").fetchall()
        sita, ram = rows[0][0], rows[1][0]
        print(f"{plan}, cut after step {stop}: "
              f"Sita {sita}, Ram {ram}, total {sita + ram}")
        conn.close()
```

```text
A, cut after step 0: Sita 2000, Ram 300, total 2300
A, cut after step 1: Sita 2000, Ram 300, total 2300
A, cut after step 2: Sita 2000, Ram 300, total 2300
A, cut after step 3: Sita 1500, Ram 800, total 2300
B, cut after step 0: Sita 2000, Ram 300, total 2300
B, cut after step 1: Sita 2000, Ram 300, total 2300
B, cut after step 2: Sita 1500, Ram 300, total 1800
B, cut after step 3: Sita 1500, Ram 300, total 1800
B, cut after step 4: Sita 1500, Ram 800, total 2300
```

**Expected conclusion:** in Plan A the total is always 2300. In Plan B, Rs 500 disappears in two cases. Commit once, when *all* the related changes are done. This is the answer to 6.6 "Check yourself" Q1. The program only closes the connection without a commit; it does not really cut the power.

## Exit ticket
**Session 1**
1. You type the wrong file name in `connect()`. What happens? *(a new, empty database is made)*
2. Put in order: fetch, connect, close, execute. *(connect, execute, fetch, close)*

**Session 2**
1. Which constraint stops a second student with roll 7? *(`UNIQUE` or `PRIMARY KEY`)*
2. Which exception does a broken constraint raise? *(`sqlite3.IntegrityError`)*

**Session 3**
1. What does `fetchone()` return when nothing matches? *(`None`)*
2. Why is `f"... WHERE name = '{name}'"` dangerous?

**Session 4**
1. What does `DELETE FROM items` do? *(removes every row)*
2. A program prints the new price, but tomorrow the old price is back. Why? *(no `commit()`)*

**Session 5**
1. What does `with conn:` never do? *(close the connection)*
2. Which clause comes last, and why: `IntegrityError` or `sqlite3.Error`? *(`sqlite3.Error`; it is the parent)*

## Common sticking points
- **"My output is different from the notes."** First question, every time: "Did you run `make_canteen.py`?" Second: "Is the file in the same folder?" To look inside the file without a program, type this in Command Prompt (Python 3.12 or newer):

  ```text
  py -m sqlite3 canteen.db "SELECT * FROM items"
  ```

  It prints the four rows as tuples. It was tested on Linux as `python3 -m sqlite3`.
- **`no such table: items`.** This is nearly always a wrong folder or file name, not a wrong table. Search the folder for an extra `.db` file of 0 bytes.
- **The missing comma.** `("Samosa")` sends six values. Say: "The comma makes the tuple, the brackets do not." The number in the error message is the length of the word.
- **Injection looks like magic.** Write the unsafe `WHERE` line on paper with a gap for the PIN, as on a form. A student writes `x' OR '1'='1` in the gap and reads the whole sentence aloud. Then give the PIN in a closed envelope: the database compares it but never reads it as a command. That is `?`.
- **Commit and rollback.** Compare with a shopping basket: you may add and remove things freely, but nothing is sold until you pay. Leaving the shop without paying is `close()` without `commit()`.
- **"database is locked".** This stops the lab when a student leaves one program or IDLE window open with a change that is not committed. The cure is to commit or close there. To show it:

  ```python
  # two_windows.py - one open transaction blocks the other connection
  import sqlite3

  first = sqlite3.connect("canteen.db")
  second = sqlite3.connect("canteen.db")
  first.execute("UPDATE items SET price = 45 WHERE id = 3")    # no commit
  print("Waiting...")
  try:
      second.execute("UPDATE items SET stock = 9 WHERE id = 3")
  except sqlite3.OperationalError as e:
      print("OperationalError:", e)
  first.rollback()                         # now the file is free
  second.execute("UPDATE items SET stock = 9 WHERE id = 3")
  print("Second connection can write now")
  first.close()
  second.close()
  ```

  ```text
  Waiting...
  OperationalError: database is locked
  Second connection can write now
  ```

  The program waits five seconds before the second line. Give each student a separate folder; a shared `canteen.db` on a network drive brings the same trouble.

## Assignment idea
**"Hostel rooms"** (take-home or lab, 1 week)
Write `hostel.py` with a table `rooms`: `number` (primary key), `beds` (above 0) and `free` (from 0 to `beds`). Write four functions: `add_room(number, beds)`, where all beds are free at first; `show_free()`, which lists rooms with free beds, most free first; `admit(number)`, which takes one bed; and `move(old, new)`, which frees a bed in one room and takes a bed in another, both or neither. A full room and a room that does not exist each give a clear message.
- Submit the program and the output of a run that shows: a normal admission, a full room, a missing room, and a `move()` that fails and changes nothing.
- In 60-100 words: what would be wrong in `move()` with a `commit()` after each `UPDATE`?

**Rubric (10 marks):** table with suitable constraints (2); placeholders everywhere, no f-string SQL (2); `move()` as one transaction (2); messages from `rowcount` and the right exceptions, child first (2); test output (1); explanation (1).
