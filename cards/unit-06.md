# Unit 6: Python SQL Database Access — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 6.1–6.2 Databases, SQLite and MySQL | 30 min | Easy | thinking SQL is part of Python | Rewrite a query for MySQL |
| 6.3 Connect, cursor, close | 30 min | Easy | a wrong file name gives no error | `area.py`: a sum done by the database |
| 6.4 Tables and constraints | 35 min | Medium | `INTEGER` accepting `"abc"` | A `students` table with rules |
| 6.5a INSERT rows | 20 min | Easy | the missing comma in `("Samosa",)` | Insert rows and print `lastrowid` |
| 6.5b SELECT and fetch | 30 min | Medium | a cursor read twice gives nothing | Three questions on `canteen.db` |
| 6.5c Placeholders and SQL injection | 25 min | Hard | "quotes around the name make it safe" | Explain an attack and its cure |
| 6.5d UPDATE and DELETE | 25 min | Medium | the forgotten `WHERE`; `rowcount` 0 | `restock.py` |
| 6.6a Commit and rollback | 45 min | Hard | the program *looks* saved without `commit()` | `fee_pay.py` as one transaction |
| 6.6b `with conn:` | 15 min | Medium | thinking `with conn:` closes | Predict three `with` forms |
| 6.7 Handling database errors | 45 min | Medium | parent clause written first | `set_price.py` with clear messages |

**Needs from before:** one-element tuples and lists of tuples (Python I); `try`/`except`, clause order, `raise` and `with` (Unit 3); functions and classes (Unit 2); f-strings (Unit 1). No SQL. **Sets up:** Unit 7 (MySQL works over a network) and Unit 8 (Django sites keep data in a database); the Unit 5 canteen app can now save its data.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.1–6.2 Databases, SQLite and MySQL

*30 min · Session 1 · Easy*

::: keyidea
A relational database keeps rows in tables, and Python sends it SQL through a module. `sqlite3` needs no installation; MySQL needs a server **and** a connector.
:::

**Open with.** The canteen app of Unit 5 makes a neat bill, then forgets it. The owner asks: "Items under Rs 100, cheapest first." "Change the price of tea." "Never two items with the same name." With a text file, each request is a new loop, and one price change rewrites the whole file.

**Board example.** Draw the `items` table (id, name, price, stock; four rows: Veg momo, Chowmein, Milk tea, Samosa). Write the language tip and leave it up: *Row = one thing. Column = one fact.* Draw Figure 6.2: program → `sqlite3` → one file; program → `mysql.connector` → network → server. Everyone runs `check_sqlite.py`. Then read `mysql_items.py` together and find the changes: `connect()` takes host, user, password, database; `%s` instead of `?`. **Do not run it:** MySQL was never tested for these notes.

**Ask the class.**

1. "A diary app on one phone, or a ticket website with thousands of users?" → **SQLite; MySQL**. One user and one file versus many writers at once. A wrong pick means they missed "one writer at a time".
2. "Is SQL part of Python?" → **no, a separate language**. Python sends it as a string and cannot check it first.
3. "The `pip` command worked, but `connect()` cannot reach MySQL. Why?" → **no server running**. The package is only the connector.

::: misconception
"I will call my practice file `sqlite3.py`." Then `import sqlite3` finds that file and `connect` does not exist. Ask the class to name every lab file after its job, never after a module.
:::

**Check before moving on.** "Change for MySQL: `cur.execute("SELECT * FROM items WHERE id = ?", (3,))`." (only `?` becomes `%s`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** List three requests the canteen owner might make. For each, say why a text file is more work than a table. *Rubric: three requests (1 each), a correct reason each (1 each).*
- **Stretch:** Using the 6.2 comparison table, list every line of `mysql_items.py` that would change for `sqlite3`, with the new line.

**Use.** Notes 6.1, 6.2, Figures 6.1–6.2, text file/SQLite/MySQL table · Exam: Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.3 Connect, cursor, close

*30 min · Session 1 · Easy*

::: keyidea
Connect, make a cursor, execute, fetch, close. **Every row comes back as a tuple**, even with one value.
:::

**Open with.** A phone call: dial, speak, hang up. A database program has the same steps: connect, execute, close.

**Board example.** `first_db.py` line by line beside Figure 6.3: `connect("lab.db")`, `cursor()`, `execute("SELECT 2 + 3")`, `fetchone()` prints `(5,)`, `close()`. Ask: "Why `(5,)` and not `5`?" Then mention `":memory:"` (no file, gone on close) and `with closing(sqlite3.connect(...))`, which closes even after an error.

**Ask the class.**

1. ConcepTest 1: `connect("canten.db")` (a typing mistake), print `Connected`, then `SELECT * FROM items`. → **B: `Connected`, then an error** (`no such table: items`). A: they think `connect()` checks the file like `open()` with `"r"`. C: they think an empty database gives no rows. Delete the new `canten.db` afterwards.
2. "When is `":memory:"` a bad choice?" → **when the data must still be there tomorrow**.
3. "How do I get the number 5, not the tuple?" → **`cur.fetchone()[0]`**.

::: misconception
"A wrong file name gives an error on the `connect()` line." It makes a **new, empty** database. When students see `no such table: items`, train the reflex: check the file name and folder first, then look for an extra `.db` file of 0 bytes.
:::

**Check before moving on.** "Put in order: fetch, connect, close, execute." (connect, execute, fetch, close)

**Assign.**

- **Easy:** Answer the three 6.3 "Check yourself" questions in writing.
- **Core:** *Your turn* `area.py`: connect to `":memory:"`, ask the database for `12 * 15`, print `Area: 180` (a number, not a tuple), close. *Rubric (4): connects and makes a cursor (1), correct `SELECT` (1), prints the number with `[0]` (1), closes (1).*
- **Stretch:** Rewrite `area.py` with `closing()`, then call `execute()` after the block and print the `ProgrammingError` message.

**Use.** Notes 6.3, Figure 6.3 · Exam: Q12 (the fixed steps).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.4 Tables and constraints

*35 min · Session 2 · Medium*

::: keyidea
Types describe the data and **constraints protect it**. Put the rules in the table, so no program can break them.
:::

**Open with.** In a text file someone can write `thirty five` as a price. In a table you write the rules once, and the database guards them for ever. *Constraint = a rule.*

**Board example.** The constraint table: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK (price > 0)`. Draw Figure 6.4 (new row → all rules obeyed? → added, or `IntegrityError`). Run `rules.py`; students first predict "Added" or "Refused" for `("Milk tea", 35)`, `("Milk tea", 40)`, `(None, 50)`, `("Samosa", -5)`. Answer: added, then refused by `UNIQUE`, `NOT NULL`, `CHECK`. Point at `IF NOT EXISTS`: safe to run again.

**Ask the class.**

1. "Which constraint stops (a) a missing name, (b) a negative stock, (c) two students with one roll?" → **(a) `NOT NULL`, (b) `CHECK (stock >= 0)`, (c) `UNIQUE` or `PRIMARY KEY`**. Mixing (a) and (c) shows they confuse "must be given" with "must differ".
2. "Why is `name` a poor primary key for students?" → **two students can share a name**, and a name may be corrected later.
3. "`IF NOT EXISTS` and the table is there. Are old rows lost?" → **no; nothing happens**. It also does not change old columns.

::: misconception
"An `INTEGER` column accepts only integers." SQLite turns `"35"` into 35 but stores `"abc"` as text, silently. Show it, then say: check input in Python with `int()`. Money: whole rupees or paisa as `INTEGER`, never `REAL`.
:::

**Check before moving on.** "Which exception does a broken constraint raise?" (`sqlite3.IntegrityError`)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** *Your turn* `students` table: automatic `id`, `roll` given and unique, `name` given, `marks` 0 to 100. Test roll 1 twice and marks 120. *Rubric (6): correct `CREATE TABLE` (2), each rule present (2), both refusals shown with messages (2).*
- **Stretch:** Practice Q9 (library `books` table with ISBN and copies).

**Use.** Notes 6.4, Figure 6.4, type and constraint tables · Exam: Q1, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5a INSERT rows

*20 min · Session 2 · Easy*

::: keyidea
Values travel in a **tuple**, one `?` for each value, in column order. `commit()` saves them; `lastrowid` tells you the new id.
:::

**Open with.** The four jobs of almost every program: create, read, update, delete, called **CRUD**. Today: create. Write on the board and leave it there: **"Run `make_canteen.py` before every example that uses `canteen.db`."**

**Board example.** `make_canteen.py`: `DROP TABLE IF EXISTS`, `CREATE TABLE items` with four rules, then `INSERT INTO items (name, price, stock) VALUES (?, ?, ?)` with `("Veg momo", 150, 20)` prints `New id: 1`; `executemany()` with three tuples prints `Rows added: 3`; `commit()`; `close()`. Run it twice: the result is the same, because it starts again each time.

**Ask the class.**

1. "Why is `id` left out of the column list?" → **SQLite chooses it** (`INTEGER PRIMARY KEY`). If they try to type ids, they missed the automatic numbering.
2. "Should `?` have quotes around it, like `'?'`?" → **never**.
3. "Why does `lastrowid` matter if SQLite chooses the id?" → **the program often needs the id afterwards**, for a bill number or to find the row again.

::: misconception
"`("Samosa")` is a tuple of one value." It is a string, so it sends six values: `Incorrect number of bindings supplied... 1, and there are 6 supplied`. Say: "The comma makes the tuple, the brackets do not." The number in the error is the length of the word.
:::

**Check before moving on.** "What is `rowcount` after a `SELECT`?" (-1; count rows with `len(cur.fetchall())`)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** On a fresh `canteen.db`, insert `Thukpa`, price 130, stock 10; print its id; commit; reopen and check it is still there. *Rubric (4): placeholders with a tuple (1), `lastrowid` printed (1), commit (1), checked after reopening (1).*
- **Stretch:** Insert three new items with one `executemany()` call and print how many rows were added.

**Use.** Notes 6.5 (INSERT) · Exam: Q5, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5b SELECT and fetch

*30 min · Session 3 · Medium*

::: keyidea
A query has up to four parts, in this order: `SELECT` columns, `FROM` table, `WHERE` rows, `ORDER BY` order. `fetchone()` gives a row or `None`; `fetchall()` gives a list.
:::

**Open with.** Everyone runs `make_canteen.py` during the starter. Write the four parts of a query on the board, one per line, with "which columns / which table / which rows / in what order".

**Board example.** `read_items.py`. Before running, ask: "What does Pizza give?" Output: `One row: (25,)`, `No match: None`, `All rows: [('Samosa', 25)]`, the menu sorted by price `DESC`, then `Again: []`. Stress: a cursor moves forward only, like an iterator (Unit 2). In `WHERE`: single `=`, `<>` for not equal, text in single quotes, `IS NULL` (never `= NULL`). Without `ORDER BY` the order is not guaranteed.

**Ask the class.**

1. ConcepTest 2: `SELECT id ... ORDER BY id` on four rows; print `fetchone()` then `len(fetchall())`. → **C: `(1,)` and `3`**. A and D: forget a row is a tuple. A and B: think `fetchall()` starts again from the first row.
2. "What do `fetchone()` and `fetchall()` give when nothing matches?" → **`None`; `[]`**.
3. "Which fetch for a search by id?" → **`fetchone()`**; a large result row by row → `for row in cur:`.

::: misconception
"The loop printed the rows, so `fetchall()` will give them again." The cursor is used up. To read again, run `execute()` again. And test for `None` before writing `row[0]`.
:::

**Check before moving on.** "What does `fetchone()` return when nothing matches?" (`None`)

**Assign.**

- **Easy:** Practice Q2, Q3.
- **Core:** In pairs, change `read_items.py` for: items under Rs 100, cheapest first; stock below 20; the price of Chowmein. Print each result neatly with an f-string. *Rubric (6): each query correct (1 each), each printed neatly (1 each).*
- **Stretch:** Print "No such item" or the price for a name the user types, using `fetchone()` and a test for `None`.

**Use.** Notes 6.5 (READ), fetch table · Exam: Q2, Q3, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5c Placeholders and SQL injection

*25 min · Session 3 · Hard*

::: keyidea
With an f-string, the user's text **becomes part of the SQL**. With `?`, it travels as a value, and the statement cannot change.
:::

**Open with.** Write the unsafe `WHERE` on paper with a gap for the PIN, like a form. A student writes `x' OR '1'='1` in the gap and reads the whole sentence aloud. Then give the PIN in a closed envelope: the database compares it but never reads it as a command. That is `?`. Say clearly: attack only your own practice database.

**Board example.** Run `injection.py` (in memory: Sita PIN 4821, marks 78; Ram PIN 1234, marks 41). Show the printed SQL line of the attack and mark the quotes: `WHERE name = 'Sita' AND pin = 'x' OR '1'='1'`. Attack result: both rows. Safe version with `?`: `[]`. Draw Figure 6.5 (f-string → text becomes SQL; placeholder → text travels as a value).

**Ask the class.**

1. "Why does the attack show Ram's marks?" → **`'1'='1'` is always true, and `OR` needs only one true side**. If they say "the PIN was guessed", they have not seen the quote end the text early.
2. "My f-string is safe: I put quotes around the name." → **wrong; the user can type a quote too**. Quotes are exactly what the attack uses.
3. "Can `?` stand for a column name the user picks?" → **no, only a value**. Compare the choice with a fixed list of names first.

::: misconception
"Placeholders are a short way to write an f-string." The value never becomes part of the SQL. Show an honest bonus: the name `D'Souza` breaks the f-string with a syntax error but works with `?`.
:::

**Check before moving on.** "Why is `f\"... WHERE name = '{name}'\"` dangerous?" (a quote in the input ends the text, and the rest runs as SQL)

**Assign.**

- **Easy:** Answer 6.5 "Check yourself" question 3 in writing.
- **Core:** Practice Q8: define SQL injection, show unsafe code with an attack input, explain why it works, show the cure. *Rubric (5, from the notes): definition (1), unsafe code with attack (1½), why it works (1), cure with placeholder (1), why the cure works (½).*
- **Stretch:** Practice Q14 (a): find the injection and the other faults in `fines_buggy.py`.

**Use.** Notes 6.5 (Why placeholders?), Figure 6.5 · Exam: Q8, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5d UPDATE and DELETE

*25 min · Session 4 · Medium*

::: keyidea
Every `UPDATE` or `DELETE` needs a `WHERE` unless you really mean **all rows**. "No row matched" is **not an error**: check `rowcount`.
:::

**Open with.** Run `make_canteen.py`. "The price of tea goes up, and Samosa is off the menu. Two statements."

**Board example.** `change_items.py`: `UPDATE items SET price = ? WHERE name = ?` with `(40, "Milk tea")` → `Updated: 1`; `SET stock = stock - ?` sells 3 momo → `1`; delete Samosa → `Deleted: 1`; delete Pizza → `Deleted: 0`. Final rows: momo stock 17, Milk tea 40, no Samosa. Then run `make_canteen.py` again and type the forgotten `WHERE` live: `UPDATE items SET price = 40` gives rowcount `4`; `conn.rollback()` brings back 150, 120, 35, 25.

**Ask the class.**

1. ConcepTest 3: `UPDATE ... WHERE name = ?` for Pizza inside `try`; print `Changed` or `Not found`, then `rowcount`. → **B: `Changed`, `0`**. A: thinks `UPDATE` adds the missing row. C: thinks no match raises an exception. D: thinks every row changes.
2. "What does `DELETE FROM items` do?" → **removes every row**.
3. "Why `if cur.rowcount == 0` and not `except`?" → **a statement that matches no row is correct SQL**, so nothing is raised.

::: misconception
"Without a match the program will tell me." It prints `Deleted: 0` and carries on. Habit to teach: first run a `SELECT` with the same `WHERE`, look at the rows, then change them. If outputs differ from the notes, ask first: "Did you run `make_canteen.py`?"
:::

**Check before moving on.** "Write the call that removes all items with stock 0. How do you know how many went?" (`DELETE FROM items WHERE stock = 0`; read `rowcount`, then commit)

**Assign.**

- **Easy:** Answer 6.5 "Check yourself" question 2.
- **Core:** *Your turn* `restock.py` (fresh `canteen.db`): insert Thukpa (130, 10) and print its id; add 5 to every stock below 20 and print the count; list name and stock, smallest first, ties by name. *Rubric (6): insert and id (1), `UPDATE` with `WHERE` and placeholders (2), rowcount printed (1), commit (1), correct `ORDER BY stock, name` (1).*
- **Stretch:** Practice Q12: a `students` program using all four operations, with output.

**Use.** Notes 6.5 (UPDATE and DELETE) · Exam: Q12, Q14 (c).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6a Commit and rollback

*45 min · Session 4 · Hard*

::: keyidea
A transaction is a group of changes that all happen or none do. **Nothing is saved until `commit()`**; `rollback()` cancels everything since the last commit.
:::

**Open with.** Sita sends Rs 500 to Ram. The program takes 500 from Sita, then the electricity fails. Where is the money? Or a shopping basket: nothing is sold until you pay. Leaving without paying is `close()` without `commit()`. *Commit = save for ever. Roll back = cancel.*

**Board example.** Run `make_canteen.py`, then `forgot.py`: `Before close: (999,)`, `Next time: (150,)`. Draw Figure 6.6 (idle → open on the first change → commit / rollback / close loses changes). Then `transfer.py`: cover the output, predict three calls. Rs 500 → sent; Rs 9000 → `CHECK` fails, rollback takes Ram's 9000 back; Gita → no account, so *we* raise from `rowcount == 0`. Total stays Rs 2300.

**Ask the class.**

1. "The program prints the new price, but tomorrow the old price is back. Why?" → **no `commit()`**. The same connection sees its own change, so it *looks* saved.
2. "In `transfer.py`, what is wrong with a `commit()` after each `UPDATE`?" → **Ram's increase becomes permanent before Sita's update is tried**; rollback cannot take it back.
3. "A statement fails. Is the earlier change in the same transaction undone too?" → **no, only the failed statement**. That is why you call `rollback()`.

::: misconception
"It printed the new value, so it is saved." Have students close and reopen in the same program, as `forgot.py` does, before they believe any change.
:::

**In-class activity (18 min, predict–run–discuss, groups of four).** "The power cut": Plan A (take, give, commit) and Plan B (take, commit, give, commit). Groups predict Sita, Ram and the total after each cut, then run `power_cut.py`. Plan A always 2300; Plan B loses Rs 500 twice. Rule: commit once, when *all* related changes are done.

**Check before moving on.** "What does `rollback()` cancel?" (every change since the last commit)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Practice Q10: insert every `name,marks` line of a file, or none if any line is bad; show both cases. *Rubric (5, from the notes): read and split lines (1), placeholder insert (1), one transaction with commit or rollback (2), both cases shown (1).*
- **Stretch:** Practice Q13 (`BusBooking`: a group gets all seats or none).

**Use.** Notes 6.6, Figure 6.6 · Interactive: Commit and rollback · Exam: Q4, Q10, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6b `with conn:`

*15 min · Session 5 · Medium*

::: keyidea
`with conn:` **commits** if the block finishes and **rolls back** if there is an exception, which then continues. It **never closes** the connection.
:::

**Open with.** Starter: 6.6 "Check yourself" question 1 (commit after each `UPDATE`). Then: "Unit 3 taught `with open()`. A connection is a context manager too, but its job is different."

**Board example.** `with_conn.py`: first block inserts Sita 5000 and commits. Second block inserts Ram 4000, then Sita again → `UNIQUE` fails, so Ram is cancelled too. Output: `Rolled back: UNIQUE constraint failed: fees.name`, `Still open: [('Sita', 5000)]`. Then draw the three-form table: `with open()` closes; `with conn:` commits or rolls back, does not close; `with closing(...)` closes, does not commit.

**Ask the class.**

1. ConcepTest 4: `n INTEGER UNIQUE`; block 1 inserts 1; block 2 inserts 2, then 1; print all rows. → **B: `[(1,)]`**. A: thinks only the failed statement is cancelled. C: thinks rollback also cancels committed work. D: thinks `with conn:` closed the connection.
2. "What two things can `with conn:` do at the end? What does it never do?" → **commit or roll back; never close**.
3. "How do I get both a transaction and a guaranteed close?" → **`with closing(...)` outside, `with conn:` inside**, as in `add_item.py`.

::: misconception
"`with conn:` works like `with open()`, so my connection is closed." It ends the *transaction*. Point to the "Still open" line of the output as the proof, then add `conn.close()` or `closing()`.
:::

**Check before moving on.** "What does `with conn:` never do?" (close the connection)

**Assign.**

- **Easy:** Copy the three-form table from memory, then check it against the notes.
- **Core:** *Your turn* `fee_pay.py`: in one `with conn:` block take Rs 1200 from Sita and add it to `College`; run twice; print balances after each run. *Rubric (5): table created and committed (1), both updates in one `with conn:` (2), `IntegrityError` caught (1), second run shows nothing changed (1).*
- **Stretch:** Practice Q13: explain how `with self.conn:` protects `book()`.

**Use.** Notes 6.6 (The short form), three-form table · Interactive: Commit and rollback · Exam: Q10, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.7 Handling database errors

*45 min · Session 5 · Medium*

::: keyidea
`IntegrityError` means bad data, `OperationalError` means the database could not do the work, `ProgrammingError` means the module was used wrongly. `sqlite3.Error` catches all three and **belongs last**.
:::

**Open with.** "A user adds Samosa twice. Another program locks the file. You misspell a table. Should your program give the same answer to all three?"

**Board example.** Run `make_canteen.py`, then `db_errors.py`: students match five mistakes to three exceptions. Duplicate Samosa → `IntegrityError`; `item`, `cost`, `SELEC` → `OperationalError`; two values for three `?` → `ProgrammingError`. Draw Figure 6.7. Then `make_canteen.py` and `add_item.py`: outer `with closing()` closes, inner `with conn:` commits or rolls back, `int()` catches `"sixty"`, `IntegrityError` before `sqlite3.Error`.

**Ask the class.**

1. "Which exception: (a) a second `Chowmein`, (b) `DELETE FORM items`, (c) `execute()` after `close()`?" → **(a) `IntegrityError`, (b) `OperationalError`, (c) `ProgrammingError`**. Calling (b) a `ProgrammingError` means they blame the module for bad SQL.
2. "In `add_item.py`, what if `except sqlite3.Error` comes first?" → **the `IntegrityError` clause never runs**; the user sees `Database problem:` instead of `Not allowed:`.
3. "`database is locked`: what usually causes it?" → **a missing `commit()` or `close()` in another program or window**.

::: misconception
"`except sqlite3.Error: pass` hides ugly messages." The row was not saved and now nobody knows. Rule for the lab: every handler shows or records the message.
:::

**Check before moving on.** "Which clause comes last, `IntegrityError` or `sqlite3.Error`, and why?" (`sqlite3.Error`; it is the parent)

**Assign.**

- **Easy:** Practice Q7.
- **Core:** *Your turn* `set_price.py`: print `Price changed`, `No such item` or `Not allowed:` for `("Samosa", 30)`, `("Pizza", 400)`, `("Samosa", 0)`. *Rubric (5): two `with` lines (1), placeholders (1), `rowcount` test for the missing item (1), child clause before parent (1), three correct outputs (1).*
- **Stretch:** Practice Q14: explain the friend's two reports and three more faults, then write the corrected program.

**Use.** Notes 6.7, Figure 6.7, exception table · Exam: Q7, Q11, Q14.
