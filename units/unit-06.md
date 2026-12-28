# Unit 6: Python SQL Database Access

## Learning objectives
By the end of this unit you will be able to:

1. Explain what a relational database is and when to use one instead of a text file. *(Understand)*
2. Check the built-in `sqlite3` module, and describe what changes when a program uses MySQL. *(Apply, Understand)*
3. Connect to a database, run SQL through a cursor and close the connection. *(Apply)*
4. Create a table with suitable types and constraints. *(Create)*
5. Insert, read, update and delete rows safely with `?` placeholders, and explain SQL injection. *(Apply, Analyse)*
6. Use commit and rollback so that related changes succeed or fail together. *(Apply)*
7. Choose the right `sqlite3` exception to handle a database error. *(Evaluate)*

## Before you start
You should already know:

- Tuples, including the one-element tuple `(5,)`, and lists of tuples (Python I, Unit 6).
- `try`/`except`/`else`/`finally`, the exception family tree, `raise` and `with` (Unit 3).
- Functions, classes and modules (Unit 2); f-strings and format specifications (Unit 1).

You do **not** need to know any SQL. This unit teaches the few statements you need.

::: check
1. (Python I, Unit 6) What is the difference between `("tea")` and `("tea",)`?
2. (Unit 3) Two clauses handle a parent exception and its child. Which must come first?
3. (Unit 3) Does `with open(...)` handle an exception, or only close the file?
:::

## The big picture
The canteen app of Unit 5 makes a neat bill and then forgets it. You could save bills in a text file, as in Unit 3. But soon the owner asks: "Show the items under Rs 100, cheapest first." "Change the price of tea." "Never allow two items with the same name." With a text file you must write a loop for each request, and rewrite the whole file to change one price.

A **database** does this work for you. You say *what* you want in a language called SQL, and the database finds it. Banks, college result systems and phone apps all keep their data this way.

```mermaid
%% caption: Figure 6.1 — Concept map of Unit 6
mindmap
  root((Unit 6))
    Basics
      Table, row, column
      SQL
      SQLite and MySQL
    Connect
      Connection
      Cursor
    Tables
      Types
      Constraints
    Change and read
      INSERT and SELECT
      UPDATE and DELETE
      Placeholders
    Safety
      Commit and rollback
      Exceptions
```

## 6.1 Introduction
A class register is already a kind of database: one line for each student, and the same columns on every line. How does a computer keep such a register?

::: definition
A **database** is an organised collection of data that programs can search and change. The software that manages it is a **database management system (DBMS)**.

A **relational database** keeps data in **tables**. A **row** (record) is one thing, such as one menu item. A **column** (field) is one fact about every thing, such as its price.

**SQL** (Structured Query Language) is the language used to talk to a relational database. One SQL command is a **statement**. A statement that asks for data is a **query**.
:::

This is the table we use in this unit. Its name is `items`:

| id | name | price | stock |
|---|---|---|---|
| 1 | Veg momo | 150 | 20 |
| 2 | Chowmein | 120 | 15 |
| 3 | Milk tea | 35 | 50 |
| 4 | Samosa | 25 | 40 |

### Two kinds of database system
**SQLite** is a small database system that works *inside* your program. The whole database is one ordinary file. **MySQL** is a **database server**: a separate program that runs all the time and answers many programs, often on other computers.

```mermaid
%% caption: Figure 6.2 — Your program reaches SQLite and MySQL in different ways
flowchart LR
  P[Python program] --> S[sqlite3 module]
  S --> F[(canteen.db file)]
  P --> M[mysql.connector package]
  M -->|network| V[MySQL server]
  V --> D[(Server's data files)]
```

| Criterion | Text file | SQLite | MySQL |
|---|---|---|---|
| Setup | none | none, comes with Python | install a server and a package |
| Where the data is | a text file | one database file | on the server |
| Finding rows | you write a loop | SQL | SQL |
| Rules for data | you check them | constraints | constraints |
| Many users writing at once | unsafe | one writer at a time | designed for it |
| Good for | notes, logs | one-computer apps, phones, learning | websites, offices |

Python database modules follow a common standard, the **DB-API**. So `connect()`, `cursor()`, `execute()`, `fetchone()` and `commit()` have the same names for SQLite and MySQL. Learn them once.

::: misconception
"SQL is part of Python." It is a separate language. Python sends SQL to the database as a *string* and gets Python values back. Python cannot check that string before it runs.
:::

::: keyidea
A relational database stores rows in tables. Python sends it SQL statements through a module such as `sqlite3`.
:::

::: check
1. In the `items` table, what does one row describe, and what does one column describe?
2. Which system would you choose for (a) a diary app on one phone, (b) a ticket website with thousands of users? Why?
3. The owner wants one price changed. Why is this more work with a text file?
:::

## 6.2 Installation
Which parts must you install before you start? For this unit, nothing.

::: definition
A **database module** (or **connector**) is a Python module that lets a program talk to one kind of database. `sqlite3` is the connector for SQLite, and it is in the standard library.
:::

### SQLite: only check it

```python
# check_sqlite.py - is SQLite ready?
import sqlite3

print("SQLite version:", sqlite3.sqlite_version)
```

```text
SQLite version: 3.45.1
```

Your number may be different; it comes with your Python. It is the version of SQLite, not of Python. From the Windows Command Prompt you can also type `py -m sqlite3 --version` (Python 3.12 and newer).

::: misconception
"I will call my practice file `sqlite3.py`." Then `import sqlite3` finds *your* file, not the real module, and you get an AttributeError that says `has no attribute 'connect'` (the other words depend on the Python version). Rename your file.
:::

### MySQL: what you would install
1. **The server.** Install MySQL Server from the MySQL website, or use one that your college runs. Create a user and an empty database there.
2. **The connector.** In the Command Prompt type:

```text
py -m pip install mysql-connector-python
```

The package name has hyphens, but you write `import mysql.connector` in the program. The package is made by Oracle, the owner of MySQL. It does **not** contain the server. (In December 2026 its page at pypi.org listed Python 3.10 to 3.14.)

### What changes in the code

::: {.example title="The same query for MySQL (not run here)"}
**Not run here:** this program needs a MySQL server, so no output is shown. It follows the official Connector/Python documentation. You will learn the SQL and the cursor in topics 6.3 and 6.5. For now, read the SQL line as: "give me the name and price of every item that costs less than Rs 100".

```python
# mysql_items.py - NOT RUN HERE: needs a MySQL server
import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1",          # this computer
    user="canteen_user",
    password="your-password",
    database="canteen",        # must already exist
)
cur = conn.cursor()
cur.execute("SELECT name, price FROM items WHERE price < %s", (100,))
for name, price in cur.fetchall():
    print(name, price)
conn.close()
```

1. **`connect()`** needs the address of the server, a user, a password and a database name. SQLite needs only a file name.
2. **`%s`** marks the place for a value. SQLite uses `?`. The `%s` is the same for text and numbers, and it has no quotes around it.
3. The cursor, `execute()` and `fetchall()` work as you will see for `sqlite3` in topics 6.3 and 6.5.
:::

| Point | `sqlite3` | `mysql.connector` |
|---|---|---|
| Install | nothing | server and package |
| `connect()` | `"canteen.db"` | `host`, `user`, `password`, `database` |
| Placeholder | `?` | `%s` |
| Running SQL | `conn.execute()` or `cur.execute()`; both return the cursor | only `cur.execute()`; it returns `None`, so fetch on the next line |
| Short unique text | `TEXT UNIQUE` | `VARCHAR(50) UNIQUE` (at most 50 characters); `TEXT UNIQUE` is refused |
| Automatic id | `INTEGER PRIMARY KEY` | `INT AUTO_INCREMENT PRIMARY KEY` |
| Parent exception | `sqlite3.Error` | `mysql.connector.Error` |
| Saving changes | `conn.commit()` | `conn.commit()` |
| `with conn:` | commits or rolls back; does not close | closes; does not commit |

Most rows will make sense after topics 6.3 to 6.7. Come back to this table then.

Never write a real password in a program that you share or upload.

::: keyidea
`sqlite3` needs no installation. For MySQL you install a server and a connector, then change the `connect()` arguments, write `%s` instead of `?`, and make the other small changes in the table above.
:::

::: check
1. A friend ran the `pip` command without an error, but `connect()` cannot reach MySQL. What may be missing?
2. Change this line for MySQL: `cur.execute("SELECT * FROM items WHERE id = ?", (3,))`.
3. Why should you not name a script `sqlite3.py`?
:::

## 6.3 DB Connection
To talk to a friend by phone you first make the call, then speak, then hang up. A database program has the same steps.

::: definition
A **connection** is an open link between your program and one database. `sqlite3.connect(name)` returns it.

A **cursor** is an object that sends SQL statements through the connection and gives you the results. `conn.cursor()` returns it.
:::

::: {.example title="The first connection"}
```python
# first_db.py - connect, ask, close
import sqlite3

conn = sqlite3.connect("lab.db")
cur = conn.cursor()
cur.execute("SELECT 2 + 3")
print(cur.fetchone())
conn.close()
```

```text
(5,)
```

1. **`connect("lab.db")`** opens the file. If there is no such file, SQLite creates an empty one in the current folder.
2. **`cursor()`** makes a cursor.
3. **`execute()`** sends one SQL statement. This one only asks for a sum.
4. **`fetchone()`** gets one row. A row is always a **tuple**, even with one value.
5. **`close()`** ends the connection.
:::

```mermaid
%% caption: Figure 6.3 — The life of a connection
sequenceDiagram
  participant P as Program
  participant C as Cursor
  participant D as Connection / database
  P->>D: connect("lab.db")
  P->>D: conn.cursor()
  D-->>P: cursor
  P->>C: execute(sql)
  C->>D: SQL statement
  D-->>C: result rows
  P->>C: fetchone()
  C-->>P: one row, a tuple
  P->>D: conn.close()
```

### A database in memory
The special name `":memory:"` makes a database in the computer's memory. No file is created, and everything disappears when you close it. It is ideal for practice and tests; many examples here use it.

### Closing even after an error
If an exception happens before `conn.close()`, the connection stays open, and Windows may refuse to delete the file. For a file you used `with`. For a connection, use `closing()` from the standard library:

```python
# close_safely.py - closing() closes the connection for us
import sqlite3
from contextlib import closing

with closing(sqlite3.connect("lab.db")) as conn:
    print(conn.execute("SELECT 10 * 4").fetchone())
try:
    conn.execute("SELECT 1")
except sqlite3.ProgrammingError as e:
    print("Error:", e)
```

```text
(40,)
Error: Cannot operate on a closed database.
```

`conn.execute()` is a short form: it makes a cursor, runs the statement and returns the cursor. This short form belongs to `sqlite3`; with MySQL, always use a cursor. Plain `with conn:` is something different and does **not** close; see topic 6.6.

Since Python 3.13, a connection that you forget to close causes a `ResourceWarning`. Python normally hides this warning, but the advice is the same: always close.

::: try
Write `area.py`. It connects to `":memory:"`, asks the database for `12 * 15`, and prints `Area: 180` (a number, not a tuple). Step 1: import, connect and make a cursor. Step 2: `cur.execute("SELECT 12 * 15")`. Finish it, and close the connection.
:::

::: misconception
"If the file name is wrong, `connect()` gives an error." It creates a **new, empty** database with the wrong name. The error comes later: `no such table: items`. If you see it, check the file name and the current folder first.
:::

::: keyidea
Connect, make a cursor, execute, fetch, close. Each row comes back as a tuple.
:::

::: check
1. Why does `first_db.py` print `(5,)` and not `5`?
2. When is `":memory:"` a bad choice?
3. You type `connect("cateen.db")` by mistake. What happens on that line?
:::

## 6.4 Creating DB Table
In a text file someone can write `thirty five` as a price. In a table, you decide the rules once and the database guards them for ever. How do you write these rules?

::: definition
**`CREATE TABLE`** is the SQL statement that makes a new table. It lists each column with a type and its rules.

A **constraint** is a rule that every row must obey. The database refuses a row that breaks it.

A **primary key** is the column that identifies each row. No two rows have the same value in it.
:::

| SQLite type | Holds | Python type |
|---|---|---|
| `INTEGER` | whole numbers | `int` |
| `REAL` | numbers with a decimal point | `float` |
| `TEXT` | text, including Nepali | `str` |
| `BLOB` | raw bytes, such as a picture | `bytes` |
| `NULL` | "no value" (not a column type) | `None` |

| Constraint | Meaning |
|---|---|
| `PRIMARY KEY` | identifies the row |
| `NOT NULL` | a value must be given |
| `UNIQUE` | no two rows may have the same value |
| `CHECK (price > 0)` | the condition must not be false |

`NOT NULL` stops `None`, but not the empty text `""` that `input()` gives when the user just presses Enter. To stop that too, write `CHECK (name <> '')`; `<>` means "not equal".

With `id INTEGER PRIMARY KEY`, SQLite fills in the id for you: 1, 2, 3 and so on.

::: {.example title="A table that protects itself"}
```python
# rules.py - four good and bad rows meet the constraints
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id    INTEGER PRIMARY KEY,
        name  TEXT NOT NULL UNIQUE,
        price INTEGER NOT NULL CHECK (price > 0)
    )
""")
rows = [("Milk tea", 35), ("Milk tea", 40), (None, 50), ("Samosa", -5)]
for row in rows:
    try:
        cur.execute("INSERT INTO items (name, price) VALUES (?, ?)", row)
        print("Added  ", row)
    except sqlite3.IntegrityError as e:
        print("Refused", row, "-", e)
conn.close()
```

```text
Added   ('Milk tea', 35)
Refused ('Milk tea', 40) - UNIQUE constraint failed: items.name
Refused (None, 50) - NOT NULL constraint failed: items.name
Refused ('Samosa', -5) - CHECK constraint failed: price > 0
```

1. **Triple quotes** let the SQL use several lines. Commas separate the columns; there is no comma after the last one.
2. **`IF NOT EXISTS`** makes the program safe to run again. Without it, the second run on a file gives `table items already exists`.
3. **The `INSERT` line** adds a row; the next topic explains it. Here, watch only the rules.
4. A broken rule raises **`sqlite3.IntegrityError`**, and the message names the rule.
:::

```mermaid
%% caption: Figure 6.4 — What happens to a new row
flowchart LR
  R[New row] --> C{All constraints obeyed?}
  C -->|Yes| A[Row added]
  C -->|No| E[IntegrityError, row refused]
```

SQL keywords may be in small or capital letters. Capitals are a custom that makes them easy to see.

**Money:** store whole rupees, or whole paisa, as `INTEGER`. A `REAL` has the small rounding errors of `float` (Python I, Unit 2).

To remove a whole table with all its rows, use `DROP TABLE items`. There is no "Are you sure?".

::: try
Write a `CREATE TABLE` for `students`: an automatic `id`, a `roll` that must be given and cannot repeat, a `name` that must be given, and `marks` from 0 to 100. Test it with roll 1 twice, and with marks 120. Step 1: `marks INTEGER CHECK (marks >= 0 AND marks <= 100)`. Finish it.
:::

::: misconception
"An `INTEGER` column in SQLite accepts only integers." SQLite is relaxed: it turns `"35"` into 35, but it stores `"abc"` as text without an error. MySQL's default settings refuse it. So convert and check input in Python with `int()`, as in Unit 3.
:::

::: keyidea
Types describe the data and constraints protect it; put the rules in the table, so that no program can break them.
:::

::: check
1. Why is `name` a poor primary key for a table of students?
2. Which constraint stops (a) a missing (`NULL`) name, (b) a negative stock, (c) two students with one roll number?
3. What does `IF NOT EXISTS` do when the table already exists? Are the old rows lost?
:::

## 6.5 INSERT, READ, UPDATE, DELETE operations
The canteen adds a new item, looks up a price, changes it, and one day removes it. Almost every program does these four things. They are called **CRUD**: create, read, update, delete.

::: definition
- **`INSERT INTO`** adds a row.
- **`SELECT`** reads rows.
- **`UPDATE`** changes values in rows that exist.
- **`DELETE FROM`** removes rows.

A **placeholder** is a `?` in the SQL that marks the place for a value. The values are given separately, in a tuple.
:::

### INSERT: adding rows

::: {.example title="Making the canteen database"}
```python
# make_canteen.py - a fresh canteen.db with four items
import sqlite3

conn = sqlite3.connect("canteen.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS items")
cur.execute("""
    CREATE TABLE items (
        id    INTEGER PRIMARY KEY,
        name  TEXT NOT NULL UNIQUE,
        price INTEGER NOT NULL CHECK (price > 0),
        stock INTEGER NOT NULL CHECK (stock >= 0)
    )
""")
sql = "INSERT INTO items (name, price, stock) VALUES (?, ?, ?)"
cur.execute(sql, ("Veg momo", 150, 20))
print("New id:", cur.lastrowid)

more = [("Chowmein", 120, 15), ("Milk tea", 35, 50), ("Samosa", 25, 40)]
cur.executemany(sql, more)
print("Rows added:", cur.rowcount)
conn.commit()
conn.close()
```

```text
New id: 1
Rows added: 3
```

1. **Name the columns** after the table name. `id` is left out, so SQLite chooses it.
2. **One `?` for each value**, in the same order as the columns. Never put quotes around `?`.
3. **`lastrowid`** is the id of the row that `execute()` just inserted.
4. **`executemany()`** runs one statement for every tuple in a list. **`rowcount`** is the number of rows changed. After a `SELECT` it is -1, so count those rows with `len(cur.fetchall())`.
5. **`commit()`** saves the changes. Without it they are lost (topic 6.6).
:::

**Run `make_canteen.py` before each example, session or exercise that uses `canteen.db`, also in topics 6.6 and 6.7.** It deletes the old table and starts again, so your output will match the notes.

### READ: SELECT
A query has up to four parts, always in this order:

```text
SELECT name, price          which columns (* means all)
FROM items                  which table
WHERE price < 130           which rows (optional)
ORDER BY price              in what order (optional)
```

In `WHERE` you can use `=`, `<>` (not equal), `<`, `<=`, `>`, `>=`, `AND` and `OR`. Note the single `=`. To find rows with no value, write `IS NULL`; `= NULL` never matches. Text values in SQL stand in single quotes: `WHERE name = 'Samosa'`. Add `DESC` after a column in `ORDER BY` for largest first. Without `ORDER BY` the order is not guaranteed.

::: {.example title="Three ways to fetch"}
```python
# read_items.py - fetchone, fetchall and a loop
import sqlite3

conn = sqlite3.connect("canteen.db")
cur = conn.cursor()

cur.execute("SELECT price FROM items WHERE name = ?", ("Samosa",))
print("One row: ", cur.fetchone())

cur.execute("SELECT price FROM items WHERE name = ?", ("Pizza",))
print("No match:", cur.fetchone())

cur.execute("SELECT name, price FROM items WHERE price < ?", (30,))
print("All rows:", cur.fetchall())

cur.execute("SELECT name, price FROM items ORDER BY price DESC")
for name, price in cur:
    print(f"{name:<10}{price:>5}")
print("Again:   ", cur.fetchall())
conn.close()
```

```text
One row:  (25,)
No match: None
All rows: [('Samosa', 25)]
Veg momo    150
Chowmein    120
Milk tea     35
Samosa       25
Again:    []
```

1. **`fetchone()`** gives the next row, or `None` if there is none. Test for `None` before you write `row[0]`.
2. **`fetchall()`** gives a list of all the remaining rows; the list is empty if there are none.
3. **A loop over the cursor** takes one row at a time, so a large table does not fill the memory.
4. **A cursor moves forward only**, like an iterator (Unit 2). After the loop nothing is left. To read again, run `execute()` again.
:::

| Need | Use | If nothing matches |
|---|---|---|
| one row, such as a search by id | `fetchone()` | `None` |
| a small result that you need as a list | `fetchall()` | `[]` |
| a large result, row by row | `for row in cur:` | the loop does not run |

### Why placeholders? SQL injection
You could build the SQL with an f-string. It looks easy, and it is one of the best-known security holes in the world.

::: definition
**SQL injection** is an attack in which a user types pieces of SQL as input, and the program runs them as part of its own statement.
:::

The next program uses your own small database in memory. A student types a name and a secret PIN (a short number) to see only their own marks.

::: {.example title="An attack on your own database, and the cure"}
```python
# injection.py - the danger of SQL built from text
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE results (name TEXT, pin TEXT, marks INTEGER)")
cur.executemany("INSERT INTO results VALUES (?, ?, ?)",
                [("Sita", "4821", 78), ("Ram", "1234", 41)])

def unsafe(name, pin):                       # never do this
    where = f"WHERE name = '{name}' AND pin = '{pin}'"
    print("  SQL:", where)
    sql = "SELECT name, marks FROM results " + where
    return cur.execute(sql).fetchall()

def safe(name, pin):
    sql = "SELECT name, marks FROM results WHERE name = ? AND pin = ?"
    return cur.execute(sql, (name, pin)).fetchall()

trick = "x' OR '1'='1"
print("Honest:", unsafe("Sita", "4821"))
print("Attack:", unsafe("Sita", trick))
print("Safe, honest:", safe("Sita", "4821"))
print("Safe, attack:", safe("Sita", trick))
conn.close()
```

```text
  SQL: WHERE name = 'Sita' AND pin = '4821'
Honest: [('Sita', 78)]
  SQL: WHERE name = 'Sita' AND pin = 'x' OR '1'='1'
Attack: [('Sita', 78), ('Ram', 41)]
Safe, honest: [('Sita', 78)]
Safe, attack: []
```

1. **The quote in `trick`** ends the PIN text early. The rest of the input becomes SQL.
2. **`'1'='1'` is always true**, and `OR` needs only one true side. So every row matches, and the attacker sees Ram's marks too.
3. **The cure is `?`.** The database receives the statement and the values separately. The whole trick is compared with the PIN as plain text. Nobody has that PIN, so no row matches.
:::

```mermaid
%% caption: Figure 6.5 — Where the user's text goes
flowchart TD
  U[User types text] --> Q{How is it used?}
  Q -->|f-string or +| J[Text becomes part of the SQL]
  J --> B[A quote can change the statement]
  Q -->|placeholder| V[Text travels as a value]
  V --> G[The statement cannot change]
```

Placeholders also help honest users. With the f-string, the name `D'Souza` breaks the SQL and gives a syntax error. With `?` it works.

A placeholder can stand only for a **value**, not for a table or column name. If the user chooses a sort column, compare the choice with a fixed list of names in your program first.

Try such attacks only on your own practice database. Attacking other people's systems is a crime. Real systems also do not store PINs and passwords as plain text.

### UPDATE and DELETE

::: {.example title="Changing and removing rows"}
```python
# change_items.py - UPDATE and DELETE with WHERE
import sqlite3

conn = sqlite3.connect("canteen.db")
cur = conn.cursor()
cur.execute("UPDATE items SET price = ? WHERE name = ?", (40, "Milk tea"))
print("Updated:", cur.rowcount)
cur.execute("UPDATE items SET stock = stock - ? WHERE id = ?", (3, 1))
print("Sold 3 momo:", cur.rowcount)
cur.execute("DELETE FROM items WHERE name = ?", ("Samosa",))
print("Deleted:", cur.rowcount)
cur.execute("DELETE FROM items WHERE name = ?", ("Pizza",))
print("Deleted:", cur.rowcount)
conn.commit()
for row in cur.execute("SELECT * FROM items ORDER BY id"):
    print(row)
conn.close()
```

```text
Updated: 1
Sold 3 momo: 1
Deleted: 1
Deleted: 0
(1, 'Veg momo', 150, 17)
(2, 'Chowmein', 120, 15)
(3, 'Milk tea', 40, 50)
```

1. **`SET`** names the column and its new value. **`stock - ?`** uses the old value of the same row.
2. **`rowcount` is 0** when no row matched. This is *not* an exception, so check `rowcount` to tell the user "no such item".
3. `execute()` returns the cursor, so you can loop over it directly.
:::

**The forgotten `WHERE`.** `WHERE` is optional, and without it the statement changes **every** row. (Run `make_canteen.py` first.)

```python
>>> import sqlite3
>>> conn = sqlite3.connect("canteen.db")
>>> cur = conn.cursor()
>>> cur.execute("UPDATE items SET price = 40").rowcount
4
>>> conn.rollback()
>>> cur.execute("SELECT price FROM items ORDER BY id").fetchall()
[(150,), (120,), (35,), (25,)]
>>> conn.close()
```

All four prices became 40. We were lucky: `rollback()` cancels changes that are not yet committed. `DELETE FROM items` would empty the table in the same way. A good habit: first run a `SELECT` with the same `WHERE`, and look at the rows.

::: try
Write `restock.py` for a fresh `canteen.db`. (a) Insert `Thukpa`, price 130, stock 10, and print its id. (b) Add 5 to the stock of every item with stock below 20, and print how many rows changed. (c) Print name and stock, smallest stock first; for equal stock, in order of name. Step 1: use `lastrowid` for (a). Step 2: `UPDATE items SET stock = stock + ? WHERE stock < ?`. Finish it.
:::

::: misconception
"`("Samosa")` is a tuple of one value." It is only a string, and a string is a sequence of letters. So `execute(sql, ("Samosa"))` sends six values: `Incorrect number of bindings supplied. The current statement uses 1, and there are 6 supplied.` Write `("Samosa",)`.
:::

::: keyidea
Values always travel through `?`, never through an f-string; and every `UPDATE` or `DELETE` needs a `WHERE` unless you really mean all rows.
:::

::: check
1. What do `fetchone()` and `fetchall()` return when no row matches?
2. Write the call that removes all items with stock 0. How do you find out how many were removed?
3. A student says, "My f-string is safe, because I put quotes around the name." What is wrong?
4. Why does `lastrowid` matter if SQLite chooses the id?
:::

## 6.6 COMMIT & ROLLBACK operation
Sita sends Rs 500 to Ram. The program takes 500 from Sita. Then the electricity fails before Ram's balance is changed. Where is the money?

::: definition
A **transaction** is a group of changes that must all happen, or not happen at all.

**Commit** makes all changes of the transaction permanent: `conn.commit()`.

**Rollback** cancels all changes since the last commit: `conn.rollback()`.
:::

You do not start a transaction yourself. By default, `sqlite3` starts one just before the first `INSERT`, `UPDATE` or `DELETE`. It stays open until you commit or roll back.

```mermaid
%% caption: Figure 6.6 — The states of a transaction
stateDiagram-v2
  [*] --> Idle: connect()
  Idle --> Open: INSERT, UPDATE or DELETE
  Open --> Open: more changes
  Open --> Idle: commit() - saved
  Open --> Idle: rollback() - cancelled
  Open --> [*]: close() - changes lost
  Idle --> [*]: close()
```

### Forgetting to commit

```python
# forgot.py - a change without commit disappears
import sqlite3

conn = sqlite3.connect("canteen.db")
conn.execute("UPDATE items SET price = 999 WHERE id = 1")
row = conn.execute("SELECT price FROM items WHERE id = 1").fetchone()
print("Before close:", row)
conn.close()                                 # no commit!

conn = sqlite3.connect("canteen.db")
row = conn.execute("SELECT price FROM items WHERE id = 1").fetchone()
print("Next time:   ", row)
conn.close()
```

```text
Before close: (999,)
Next time:    (150,)
```

The same connection sees its own change, so the program *looks* correct. There is no error message. This is a very common mistake.

### All or nothing

::: {.example title="A safe money transfer"}
```python
# transfer.py - both updates, or none
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""CREATE TABLE accounts (
    name    TEXT PRIMARY KEY,
    balance INTEGER NOT NULL CHECK (balance >= 0))""")
cur.executemany("INSERT INTO accounts VALUES (?, ?)",
                [("Sita", 2000), ("Ram", 300)])
conn.commit()

def transfer(sender, receiver, amount):
    try:
        if amount <= 0:
            raise ValueError("amount must be above 0")
        for name, change in [(receiver, amount), (sender, -amount)]:
            cur.execute("UPDATE accounts SET balance = balance + ? "
                        "WHERE name = ?", (change, name))
            if cur.rowcount == 0:
                raise ValueError(f"no account for {name}")
    except (ValueError, sqlite3.Error) as e:
        conn.rollback()
        print("Cancelled:", e)
    else:
        conn.commit()
        print("Sent Rs", amount)
    print("  ", cur.execute("SELECT * FROM accounts").fetchall())

transfer("Sita", "Ram", 500)
transfer("Sita", "Ram", 9000)
transfer("Gita", "Ram", 100)
conn.close()
```

```text
Sent Rs 500
   [('Sita', 1500), ('Ram', 800)]
Cancelled: CHECK constraint failed: balance >= 0
   [('Sita', 1500), ('Ram', 800)]
Cancelled: no account for Gita
   [('Sita', 1500), ('Ram', 800)]
```

1. **First call:** both updates work, so `else` commits them together.
2. **Second call:** Ram's balance is already increased by 9000 when Sita's update breaks the `CHECK`. The rollback takes the 9000 back. Without it, Ram would keep free money.
3. **Third call:** there is no Gita. SQL gives no exception, so *we* check `rowcount` and raise one. Ram's 100 is taken back too.
4. The total stays Rs 2300 in every case.
:::

A failed statement is undone alone; the earlier changes of the transaction are still waiting. That is why you must call `rollback()`.

::: {.interactive file="transaction.html"}
Suppose the handler has no `rollback()`. The calls are `transfer("Sita", "Ram", 9000)` and then `transfer("Sita", "Ram", 100)`. Predict both balances in the file at the end. Choose "No rollback" on the page, type the two calls and check. Then try a power cut between the two updates of the correct version.
:::

### The short form: with conn
A connection is also a context manager (Unit 3). Its `__exit__` **commits** if the block finished, and **rolls back** if there was an exception. Then the exception continues.

```python
# with_conn.py - commits or rolls back, but does not close
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE fees (name TEXT UNIQUE, amount INTEGER)")
with conn:
    conn.execute("INSERT INTO fees VALUES (?, ?)", ("Sita", 5000))
try:
    with conn:
        conn.execute("INSERT INTO fees VALUES (?, ?)", ("Ram", 4000))
        conn.execute("INSERT INTO fees VALUES (?, ?)", ("Sita", 6000))
except sqlite3.IntegrityError as e:
    print("Rolled back:", e)
print("Still open:", conn.execute("SELECT * FROM fees").fetchall())
conn.close()
```

```text
Rolled back: UNIQUE constraint failed: fees.name
Still open: [('Sita', 5000)]
```

The second block failed at Sita's row, so Ram's row was cancelled too. After both blocks, the connection still works: `with conn:` did **not** close it.

| Form | When the block ends well | After an exception | Closes? |
|---|---|---|---|
| `with open(...) as f:` | file closed | file closed | yes |
| `with conn:` | commit | rollback | **no** |
| `with closing(sqlite3.connect(...)) as conn:` | no commit | no commit | yes |

### A note on Python versions
Python 3.12 added an argument `autocommit` to `connect()`. If you do not give it, Python 3.12, 3.14 and 3.15 all work as described above. With `autocommit=False`, which the documentation recommends for new programs, a transaction is always open. Then even `CREATE TABLE` needs a commit. The documentation says this will become the default in a future version. So commit after every group of changes, **including `CREATE TABLE`**, and your programs will work either way.

::: try
Use the `accounts` table of `transfer.py`. Write `fee_pay.py`: in one `with conn:` block take Rs 1200 from Sita and add it to an account `College` (start: 0). Run the payment twice, and print the balances after each run. Step 1: create the table and commit. Step 2: write a function `pay()` with `try:`, then `with conn:`, then two updates. Finish it.
:::

::: misconception
"`with conn:` works like `with open()`, so my connection is closed." It ends the *transaction*, not the connection. Call `conn.close()` as well, or use `closing()`.
:::

::: keyidea
Commit when every step has succeeded, roll back when any step fails, and close the connection separately.
:::

::: check
1. In `transfer.py`, what would be wrong with a `commit()` after each `UPDATE`?
2. Your program prints the new row, but the next run does not find it. What did you forget?
3. What two things can `with conn:` do at the end of the block? What does it never do?
:::

## 6.7 Handling Errors
A user adds "Samosa" a second time. Another program has locked the file. You misspell a table name. Should your program give the same answer to all three?

::: definition
**`sqlite3.Error`** is the parent class of the exceptions of the `sqlite3` module.

- **`IntegrityError`**: a constraint is broken. The *data* is wrong.
- **`OperationalError`**: the database cannot do the work: wrong SQL, no such table, a locked file.
- **`ProgrammingError`**: the module is used wrongly: a closed connection, or the wrong number of values.
:::

```mermaid
%% caption: Figure 6.7 — The main exceptions of sqlite3
flowchart TD
  X[Exception] --> E[sqlite3.Error]
  E --> D[DatabaseError]
  D --> I[IntegrityError]
  D --> O[OperationalError]
  D --> P[ProgrammingError]
```

::: {.example title="Which mistake gives which exception?"}
(Run `make_canteen.py` first.)

```python
# db_errors.py - five mistakes and their exceptions
import sqlite3

conn = sqlite3.connect("canteen.db")
insert = "INSERT INTO items (name, price, stock) VALUES (?, ?, ?)"
tests = [
    (insert, ("Samosa", 30, 10)),
    ("SELECT * FROM item", ()),
    ("SELECT cost FROM items", ()),
    ("SELEC * FROM items", ()),
    (insert, ("Thukpa", 130)),
]
for sql, values in tests:
    try:
        conn.execute(sql, values)
    except sqlite3.Error as e:
        print(f"{type(e).__name__}: {e}")
conn.close()
```

```text
IntegrityError: UNIQUE constraint failed: items.name
OperationalError: no such table: item
OperationalError: no such column: cost
OperationalError: near "SELEC": syntax error
ProgrammingError: Incorrect number of bindings supplied. The current statement uses 3, and there are 2 supplied.
```

One clause, `except sqlite3.Error`, caught them all, because they are its descendants. The empty tuple `()` means "no values".
:::

| Exception | Who must act | Good response |
|---|---|---|
| `IntegrityError` | the user | explain the rule, ask again |
| `OperationalError` | depends on the message | locked: try again later; wrong SQL: correct the code |
| `ProgrammingError` | the programmer | correct the code |
| `sqlite3.Error` | anyone | last clause: show the message, stop cleanly |

**"database is locked".** SQLite lets only one connection write at a time. If another program has an open transaction, yours waits five seconds and then raises an `OperationalError` with this message. The usual cause is a missing `commit()` or `close()` in another program or window.

### A complete, careful function
Now join the ideas: placeholders, commit, rollback, handlers in the right order and a guaranteed close.

::: {.example title="Adding an item with clear messages"}
(Run `make_canteen.py` first.)

```python
# add_item.py - every idea of this unit in one function
import sqlite3
from contextlib import closing

def add_item(filename, name, price, stock):
    try:
        with closing(sqlite3.connect(filename)) as conn:
            with conn:
                cur = conn.execute(
                    "INSERT INTO items (name, price, stock) "
                    "VALUES (?, ?, ?)", (name, int(price), int(stock)))
            print(f"Added {name} with id {cur.lastrowid}")
    except ValueError:
        print("Price and stock must be whole numbers")
    except sqlite3.IntegrityError as e:
        print("Not allowed:", e)
    except sqlite3.Error as e:
        print("Database problem:", e)

add_item("canteen.db", "Thukpa", "130", "10")
add_item("canteen.db", "Samosa", "30", "10")
add_item("canteen.db", "Lassi", "sixty", "10")
add_item("canteen.db", "Lassi", "60", "-1")
add_item("wrong.db", "Lassi", "60", "10")
```

```text
Added Thukpa with id 5
Not allowed: UNIQUE constraint failed: items.name
Price and stock must be whole numbers
Not allowed: CHECK constraint failed: stock >= 0
Database problem: no such table: items
```

1. **Outer `with closing(...)`** closes the connection in every case.
2. **Inner `with conn:`** commits, or rolls back and lets the exception continue.
3. **`int()`** catches bad numbers before they reach the relaxed `INTEGER` column.
4. **`IntegrityError` comes before `sqlite3.Error`**: the child before the parent.
:::

This function knows nothing about windows. So a "Save" button of the Unit 5 app can use the same design: its handler reads the entries and calls a function like this one.

::: try
Write `set_price.py` with a function `set_price(name, price)` for a fresh `canteen.db`. It prints `Price changed`, or `No such item`, or `Not allowed:` with the message. Test it with `("Samosa", 30)`, `("Pizza", 400)` and `("Samosa", 0)`. Step 1: copy the two `with` lines and the order of clauses. Step 2: test `cur.rowcount` for a missing item. Finish it.
:::

::: misconception
"I will write `except sqlite3.Error: pass`, so the user sees no ugly messages." The row was not saved, and now nobody knows. Always show or record the message.
:::

::: keyidea
`IntegrityError` means bad data, `OperationalError` means the database could not do the work, and `sqlite3.Error` catches both and belongs last.
:::

::: check
1. Which exception does each give: (a) a second item called `Chowmein`, (b) `DELETE FORM items`, (c) `conn.execute()` after `conn.close()`?
2. In `add_item.py`, what changes if `except sqlite3.Error` is written first?
3. Why does `UPDATE ... WHERE name = 'Pizza'` need an `if` and not an `except`?
:::

## Connections
Unit 3 gave you the tools that keep this unit safe: the order of `except` clauses, `raise`, and the context manager behind `with conn:`. The rows are the tuples of Python I, and a cursor behaves like the iterators of Unit 2. The canteen app of Unit 5 can now keep its data.

MySQL works over a network; Unit 7 (network programming) shows how two programs talk in that way. Unit 8 includes an overview of Django, a tool for building websites, which normally keep their data in a database.

In industry, placeholders and transactions are not optional: every bank payment and online order depends on them.

## Summary
- A relational database keeps rows in tables; SQL is the language for creating, reading and changing them.
- `sqlite3` comes with Python. MySQL needs a server and `mysql-connector-python`, other `connect()` arguments, `%s` instead of `?`, and a cursor for every statement.
- The steps are always: connect, cursor, execute, fetch or commit, close.
- `PRIMARY KEY`, `NOT NULL`, `UNIQUE` and `CHECK` let the database refuse bad rows.
- Send values through placeholders in a tuple; SQL built with f-strings allows SQL injection.
- `fetchone()` gives a row or `None`, `fetchall()` gives a list, and a loop over the cursor takes one row at a time.
- `lastrowid` is the new id; `rowcount` is the number of changed rows, and 0 is not an error.
- `UPDATE` and `DELETE` without `WHERE` affect every row.
- Nothing is saved until `commit()`; `rollback()` cancels everything since the last commit.
- `with conn:` commits or rolls back, but never closes the connection.
- Catch `IntegrityError` for bad data first, and `sqlite3.Error` last.

## Key terms
| Term | Meaning |
|---|---|
| Database | an organised collection of data that programs can search and change |
| DBMS | the software that manages a database |
| Relational database | a database that keeps data in tables |
| Table / row / column | the whole grid / one record / one fact about every record |
| SQL | the language used to talk to a relational database |
| Statement / query | one SQL command / a statement that asks for data |
| SQLite / MySQL | a database inside your program, in one file / a separate database server |
| Database server | a program that runs all the time and answers other programs |
| DB-API | the standard that Python database modules follow |
| Connector | a Python module that talks to one kind of database |
| Connection | an open link between a program and a database |
| Cursor | the object that runs SQL and gives the results |
| `CREATE TABLE` | the statement that makes a new table |
| Constraint | a rule that every row must obey |
| Primary key | the column that identifies each row |
| NULL | "no value"; `None` in Python |
| CRUD | create, read, update, delete |
| Placeholder | `?` (or `%s` in MySQL), the place for a value |
| SQL injection | an attack that puts SQL into a program through its input |
| Transaction | changes that all happen or do not happen at all |
| Commit / rollback | make the changes permanent / cancel them |
| IntegrityError | the exception for a broken constraint |
| OperationalError | the exception when the database cannot do the work |
| ProgrammingError | the exception for wrong use of the module |
| `sqlite3.Error` | parent class of the module's exceptions |

## Practice questions

### Short answer
**Q1.** Define primary key. What does the `NOT NULL` constraint do? *[2 marks · Remember]*

**Q2.** Differentiate between `fetchone()` and `fetchall()`. *[2 marks · Understand]*

**Q3.** Write an SQL query that shows the name and stock of all items with stock below 20, smallest stock first. *[2 marks · Apply]*

**Q4.** What is the purpose of `commit()` and `rollback()`? *[2 marks · Remember]*

**Q5.** `cur.execute("SELECT * FROM items WHERE name = ?", ("Milk tea"))` raises a ProgrammingError. Explain why, and correct it. *[2 marks · Analyse]*

**Q6.** A program uses `sqlite3`. State two changes in the code that are needed for MySQL. *[2 marks · Understand]*

**Q7.** Name the exception raised by each: (a) a `UNIQUE` rule is broken, (b) the table does not exist. Which class catches both? *[2 marks · Remember]*

### Medium answer
**Q8.** What is SQL injection? Show with an example how it happens and how it is prevented. *[5 marks · Understand]*

**Q9.** Create a table `books` for a college library with an automatic id, a title, a unique ISBN (a book's code number, stored as text) and the number of copies, which cannot be negative. Explain each constraint, and show what happens to a row with -1 copies. *[5 marks · Apply]*

**Q10.** Each line of a file should be `name,marks`. Write a program that inserts all lines into a table, or none if any line is bad. Show both cases. *[5 marks · Apply]* *(links Unit 3)*

**Q11.** Explain the exceptions of the `sqlite3` module with their family tree. In what order should the `except` clauses be written? *[5 marks · Understand]*

### Long answer
**Q12.** Explain the INSERT, SELECT, UPDATE and DELETE operations from Python. Write a program for a `students` table (roll, name, marks) that uses all four and shows the output. *[10 marks · Apply]*

**Q13.** What is a transaction? Design a class `BusBooking` that stores seats in a database. Its method `book(names)` books one seat for each person in a group, or no seat at all if there are too few. Explain how commit and rollback protect the data. *[10 marks · Create]* *(links Unit 2)*

### Application
**Q14.** A friend wrote this program for library fines. She reports: "The first time it prints Saved, but nothing is saved. The second time it crashes." *[10 marks · Evaluate]*

```python
# fines_buggy.py - library fines with several mistakes
import sqlite3
conn = sqlite3.connect("fines.db")
cur = conn.cursor()
cur.execute("CREATE TABLE fines (name TEXT, amount INTEGER)")
name = input("Name: ")
amount = input("Fine: ")
cur.execute(f"INSERT INTO fines VALUES ('{name}', {amount})")
cur.execute("UPDATE fines SET amount = 0")   # Hari has paid
print("Saved")
conn.close()
```

(a) Explain both reports, and find three more problems. (b) Write a corrected program that adds one fine and lists all fines. It must refuse a fine that is not a whole number above 0. Show sample runs for `D'Souza` with 50, `Sita` with `abc`, and `Ram` with -20. (c) Write the correct statement for "Hari has paid", and explain how to check that it changed a row.

## Answers

### Before you start
1. `("tea")` is the string `"tea"`; `("tea",)` is a tuple with one element. The comma makes the tuple. You will need it in almost every `execute()` call.
2. The child, because Python runs only the first clause that matches, and the parent also matches the child's exceptions.
3. It only closes the file. The exception continues, and you need `try`/`except` to handle it.

### 6.1 Introduction
1. A row describes one menu item with all its facts. A column gives one fact, such as the price, for every item.
2. (a) SQLite: one user on one device, no server to set up, and one file. (b) MySQL: many users write at the same time, and the program and the data can be on different computers.
3. The new line may have a different length, so you must read the whole file, change the line in memory and write everything back (Unit 3). In SQL it is one `UPDATE` statement.

### 6.2 Installation
1. The MySQL **server**. The package is only the connector; a server must be installed and running, with a user and a database. Wrong `connect()` arguments are another possible cause.
2. `cur.execute("SELECT * FROM items WHERE id = %s", (3,))`. Only the placeholder changes.
3. `import sqlite3` would find your own script instead of the real module, so `sqlite3.connect` would not exist.

### 6.3 DB Connection
1. Every row is a tuple, even if the query asks for one value. `cur.fetchone()[0]` gives 5.
2. When the data must still be there tomorrow. An in-memory database disappears when the connection is closed.
3. No error. SQLite creates a new empty file `cateen.db`. The first query on `items` then fails with `no such table: items`.

**Your turn:**

```python
# area.py - a calculation done by the database
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("SELECT 12 * 15")
row = cur.fetchone()
print("Area:", row[0])
conn.close()
```

```text
Area: 180
```

### 6.4 Creating DB Table
1. Two students can have the same name, so the name does not identify one row. A name may also be corrected later. Use an id or a roll number.
2. (a) `NOT NULL`. (b) `CHECK (stock >= 0)`. (c) `UNIQUE` (or `PRIMARY KEY`) on the roll number.
3. It does nothing: the old table and its rows stay. It also does not change the old columns, so after you change the design you must drop the table and create it again.

**Your turn:**

```python
# student_table.py - roll is unique, marks are 0 to 100
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE students (
        id    INTEGER PRIMARY KEY,
        roll  INTEGER NOT NULL UNIQUE,
        name  TEXT NOT NULL,
        marks INTEGER CHECK (marks >= 0 AND marks <= 100)
    )
""")
sql = "INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)"
for row in [(1, "Sita", 78), (1, "Ram", 64), (2, "Hari", 120)]:
    try:
        conn.execute(sql, row)
        print("Added", row)
    except sqlite3.IntegrityError as e:
        print("Refused:", e)
conn.close()
```

```text
Added (1, 'Sita', 78)
Refused: UNIQUE constraint failed: students.roll
Refused: CHECK constraint failed: marks >= 0 AND marks <= 100
```

### 6.5 INSERT, READ, UPDATE, DELETE operations
1. `fetchone()` returns `None`; `fetchall()` returns an empty list `[]`.
2. `cur.execute("DELETE FROM items WHERE stock = 0")`, or with a placeholder and `(0,)`. Then read `cur.rowcount`, and commit.
3. The user can type a quote too. It ends the text early, and the rest of the input becomes SQL. Quotes are exactly what the attack uses; only a placeholder keeps the input as a value.
4. Your program often needs the id afterwards, for example to print a bill number or to find the row again. `lastrowid` tells you which id SQLite chose.

**Your turn:**

```python
# restock.py - insert, update and an ordered list
import sqlite3

conn = sqlite3.connect("canteen.db")
cur = conn.cursor()
cur.execute("INSERT INTO items (name, price, stock) VALUES (?, ?, ?)",
            ("Thukpa", 130, 10))
print("Id:", cur.lastrowid)
cur.execute("UPDATE items SET stock = stock + ? WHERE stock < ?", (5, 20))
print("Restocked:", cur.rowcount)
conn.commit()
for name, stock in cur.execute(
        "SELECT name, stock FROM items ORDER BY stock, name"):
    print(f"{name:<10}{stock:>4}")
conn.close()
```

```text
Id: 5
Restocked: 2
Thukpa      15
Chowmein    20
Veg momo    20
Samosa      40
Milk tea    50
```

### 6.6 COMMIT & ROLLBACK operation
1. Ram's increase would be permanent before Sita's update is tried. If that update fails, `rollback()` cannot take Ram's money back, because it cancels only changes since the last commit.
2. `conn.commit()`. The same connection sees its own uncommitted changes, but they are lost when it closes.
3. It commits if the block finished normally, or rolls back if there was an exception. It never closes the connection.

**Your turn:**

```python
# fee_pay.py - the college fee as one transaction
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE accounts (
    name    TEXT PRIMARY KEY,
    balance INTEGER NOT NULL CHECK (balance >= 0))""")
conn.executemany("INSERT INTO accounts VALUES (?, ?)",
                 [("Sita", 2000), ("College", 0)])
conn.commit()

def pay():
    sql = "UPDATE accounts SET balance = balance + ? WHERE name = ?"
    try:
        with conn:
            conn.execute(sql, (1200, "College"))
            conn.execute(sql, (-1200, "Sita"))
        print("Paid")
    except sqlite3.IntegrityError as e:
        print("Not paid:", e)
    print(conn.execute("SELECT * FROM accounts").fetchall())

pay()
pay()
conn.close()
```

```text
Paid
[('Sita', 800), ('College', 1200)]
Not paid: CHECK constraint failed: balance >= 0
[('Sita', 800), ('College', 1200)]
```

In the second run the college first gets 1200 more, then Sita's update fails. `with conn:` rolls back both.

### 6.7 Handling Errors
1. (a) `IntegrityError`, because `name` is `UNIQUE`. (b) `OperationalError`: `FORM` is a syntax error. (c) `ProgrammingError`: the connection is closed.
2. It also matches an `IntegrityError`, so the second clause for `IntegrityError` can never run. The user sees `Database problem:` instead of `Not allowed:`.
3. A statement that matches no row is correct SQL, so no exception is raised. Only `rowcount == 0` shows that nothing changed.

**Your turn:**

```python
# set_price.py - three clear results
import sqlite3
from contextlib import closing

def set_price(name, price):
    try:
        with closing(sqlite3.connect("canteen.db")) as conn:
            with conn:
                cur = conn.execute(
                    "UPDATE items SET price = ? WHERE name = ?",
                    (price, name))
            if cur.rowcount == 0:
                print("No such item")
            else:
                print("Price changed")
    except sqlite3.IntegrityError as e:
        print("Not allowed:", e)
    except sqlite3.Error as e:
        print("Database problem:", e)

set_price("Samosa", 30)
set_price("Pizza", 400)
set_price("Samosa", 0)
```

```text
Price changed
No such item
Not allowed: CHECK constraint failed: price > 0
```

### Practice questions
**Q1.** A primary key is the column that identifies each row of a table; no two rows can have the same value in it, for example a student's id. `NOT NULL` means that a value must be given for the column. The database refuses a row without it and raises an IntegrityError.

**Q2.** `fetchone()` returns the next row as one tuple, or `None` if no row is left. `fetchall()` returns a list of all the remaining rows, or an empty list. Use `fetchone()` for a search by id, and `fetchall()` when a small result is needed as a list.

**Q3.** `WHERE` chooses the rows, and `ORDER BY` sorts them, smallest first by default:

```text
SELECT name, stock FROM items WHERE stock < 20 ORDER BY stock
```

**Q4.** `commit()` makes all changes of the current transaction permanent. `rollback()` cancels all changes since the last commit. Together they make sure that related changes all happen or do not happen at all, for example the two updates of a money transfer.

**Q5.** `("Milk tea")` is a string, not a tuple, because there is no comma. A string is a sequence of 8 characters, so `sqlite3` receives 8 values for one `?`. Correct: `cur.execute("SELECT * FROM items WHERE name = ?", ("Milk tea",))`.

**Q6.** (1) Import `mysql.connector` and give `connect()` the `host`, `user`, `password` and `database` instead of a file name. (2) Write `%s` instead of `?` as the placeholder. (The exceptions are then in `mysql.connector`, for example `mysql.connector.Error`.)

**Q7.** (a) `sqlite3.IntegrityError`. (b) `sqlite3.OperationalError`. Both are descendants of `sqlite3.Error`, so `except sqlite3.Error` catches both.

**Q8.** Marking points: definition (1 mark); unsafe code with an attack input (1½ marks); why it works (1 mark); the cure with a placeholder (1 mark); why the cure works (½ mark).

Model answer: SQL injection is an attack in which a user types pieces of SQL as input, and the program runs them as part of its own statement. It is possible when the program builds the SQL with an f-string or with `+`. Suppose a program shows marks only to a student who knows a PIN:

```python
# sql_attack.py - the unsafe and the safe query
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE results (name TEXT, pin TEXT, marks INTEGER)")
conn.execute("INSERT INTO results VALUES ('Sita', '4821', 78)")
conn.execute("INSERT INTO results VALUES ('Ram', '1234', 41)")

pin = "x' OR '1'='1"                         # typed by the attacker
bad = f"SELECT name, marks FROM results WHERE pin = '{pin}'"
print("Unsafe:", conn.execute(bad).fetchall())
good = "SELECT name, marks FROM results WHERE pin = ?"
print("Safe:  ", conn.execute(good, (pin,)).fetchall())
conn.close()
```

```text
Unsafe: [('Sita', 78), ('Ram', 41)]
Safe:   []
```

In the unsafe query, the quote in the input ends the PIN text early. The condition becomes `pin = 'x' OR '1'='1'`. The second part is always true, so every row is returned and the attacker sees all marks without any PIN. In other programs the attacker could change data in the same way.

The cure is a placeholder. The SQL contains only `?`, and the value is given separately in a tuple. The database never reads the value as SQL; it compares the whole text with the stored PINs, and nothing matches. Placeholders also let honest names such as `D'Souza` work. In MySQL the placeholder is `%s`. Putting quotes around the value in an f-string is not a cure, because the attacker can type quotes too.

**Q9.** Marking points: correct `CREATE TABLE` (2 marks); explanation of each constraint (2 marks); the refused row with its exception (1 mark).

Model answer:

```python
# books_table.py - constraints for a library
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""
    CREATE TABLE books (
        id     INTEGER PRIMARY KEY,
        title  TEXT NOT NULL,
        isbn   TEXT NOT NULL UNIQUE,
        copies INTEGER NOT NULL CHECK (copies >= 0)
    )
""")
sql = "INSERT INTO books (title, isbn, copies) VALUES (?, ?, ?)"
cur = conn.execute(sql, ("Learning Python", "ISBN-A", 3))
print("Added, id", cur.lastrowid)
try:
    conn.execute(sql, ("Python Crash Course", "ISBN-B", -1))
except sqlite3.IntegrityError as e:
    print("Refused:", e)
conn.commit()
conn.close()
```

```text
Added, id 1
Refused: CHECK constraint failed: copies >= 0
```

- `id INTEGER PRIMARY KEY` identifies each row. SQLite gives the numbers 1, 2, 3 automatically, so the program leaves `id` out of the `INSERT`.
- `title TEXT NOT NULL` means that every book must have a title. Two books may have the same title, so it is not `UNIQUE`.
- `isbn TEXT NOT NULL UNIQUE` means that each ISBN is given and appears only once. It is text, because it is a code and nobody calculates with it.
- `copies INTEGER NOT NULL CHECK (copies >= 0)` allows 0 but refuses negative numbers.

The row with -1 copies breaks the `CHECK` rule. The database refuses the row and raises `sqlite3.IntegrityError`. The first book is not affected, and the program can explain the problem to the user. The rule is in the table, so every program that uses this database must obey it, not only this one.

**Q10.** Marking points: reading and splitting lines (1 mark); placeholder insert (1 mark); one transaction with commit or rollback (2 marks); both cases shown (1 mark).

Model answer:

```python
# load_class.py - all lines, or none
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE marks (name TEXT NOT NULL, marks INTEGER)")
conn.commit()

def load(filename):
    try:
        with open(filename, encoding="utf-8") as f, conn:
            for line in f:
                name, marks = line.strip().split(",")
                conn.execute("INSERT INTO marks VALUES (?, ?)",
                             (name, int(marks)))
    except (OSError, ValueError, sqlite3.Error) as e:
        print(filename, "not loaded:", e)
    else:
        print(filename, "loaded")
    print(conn.execute("SELECT * FROM marks").fetchall())

with open("bad.csv", "w", encoding="utf-8") as f:
    f.write("Sita,78\nRam,absent\n")
with open("good.csv", "w", encoding="utf-8") as f:
    f.write("Sita,78\nRam,64\n")
load("bad.csv")
load("good.csv")
conn.close()
```

```text
bad.csv not loaded: invalid literal for int() with base 10: 'absent'
[]
good.csv loaded
[('Sita', 78), ('Ram', 64)]
```

The whole loop is one transaction. In `bad.csv`, Sita's row is inserted first. Then `int("absent")` raises a ValueError. The connection, used as a context manager in the `with` statement, rolls back, so Sita's row is cancelled too, and the table stays empty. The same `with` closes the file. The exception then continues to the `except` clause, which prints the reason. In `good.csv` every line works, so the connection commits both rows together. The user can correct the bad file and load it again without getting Sita twice. A line without a comma is also a ValueError, because the two names cannot be filled.

**Q11.** Marking points: family tree (1½ marks); three exceptions with causes (2 marks); order with the reason (1 mark); example (½ mark).

Model answer: All exceptions of the module descend from `sqlite3.Error`, which is a child of `Exception`:

```text
Exception
  sqlite3.Error
    DatabaseError
      IntegrityError
      OperationalError
      ProgrammingError
```

`IntegrityError` is raised when a row breaks a constraint, for example a second item with the same name in a `UNIQUE` column. The data is wrong, so the program should explain the rule and ask the user again. `OperationalError` is raised when the database cannot do the work: the table does not exist, the SQL has a syntax error, or another program has locked the file. `ProgrammingError` is raised when the module is used wrongly, for example with the wrong number of values for the placeholders or after the connection is closed. The programmer must correct the code.

Python runs only the first `except` clause that matches, and a parent class also matches its children. So the specific exceptions come first and `sqlite3.Error` comes last:

```python
# clause_order.py - child before parent
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE rolls (roll INTEGER UNIQUE)")
for sql in ["INSERT INTO rolls VALUES (1)", "INSERT INTO rolls VALUES (1)",
            "INSERT INTO roll VALUES (2)"]:
    try:
        conn.execute(sql)
        print("Added")
    except sqlite3.IntegrityError as e:
        print("Wrong data:", e)
    except sqlite3.Error as e:
        print("Database problem:", e)
conn.commit()
conn.close()
```

```text
Added
Wrong data: UNIQUE constraint failed: rolls.roll
Database problem: no such table: roll
```

If `sqlite3.Error` came first, it would also catch the IntegrityError, and the special message would never be shown. After an error, the program should also roll back the open transaction if earlier changes belong to the same group.

**Q12.** Marking points: explanation of the four statements (4 marks); placeholders and commit (2 marks); correct program (3 marks); output (1 mark).

Model answer: A Python program works with a database in fixed steps. It connects with `sqlite3.connect()`, makes a cursor, sends SQL with `execute()`, saves changes with `commit()` and closes the connection.

**INSERT** adds a row: `INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)`. The values are given in a tuple, one for each placeholder. `executemany()` inserts a list of tuples with one call. For a single insert, `lastrowid` gives the id of the new row.

**SELECT** reads rows. It names the columns, then `FROM` and the table. `WHERE` chooses rows and `ORDER BY` sorts them. `fetchone()` returns one tuple or `None`, `fetchall()` returns a list, and a loop over the cursor takes one row at a time.

**UPDATE** changes values in existing rows: `UPDATE students SET marks = ? WHERE roll = ?`. **DELETE** removes rows: `DELETE FROM students WHERE roll = ?`. In both, `WHERE` is very important: without it, every row is changed or removed. `rowcount` tells how many rows were affected; 0 means that no row matched.

```python
# students_crud.py - create, read, update, delete
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""CREATE TABLE students (
    roll  INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    marks INTEGER CHECK (marks >= 0 AND marks <= 100))""")

def show(title):
    print(title)
    for roll, name, marks in cur.execute(
            "SELECT roll, name, marks FROM students ORDER BY marks DESC"):
        print(f"  {roll}  {name:<6}{marks:>4}")

cur.executemany("INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)",
                [(1, "Sita", 78), (2, "Ram", 41), (3, "Hari", 64)])
show("After INSERT")

cur.execute("UPDATE students SET marks = ? WHERE roll = ?", (70, 2))
print("Updated:", cur.rowcount)
cur.execute("DELETE FROM students WHERE roll = ?", (3,))
print("Deleted:", cur.rowcount)
conn.commit()
show("After UPDATE and DELETE")

cur.execute("SELECT name FROM students WHERE roll = ?", (3,))
print("Roll 3:", cur.fetchone())
conn.close()
```

```text
After INSERT
  1  Sita    78
  3  Hari    64
  2  Ram     41
Updated: 1
Deleted: 1
After UPDATE and DELETE
  1  Sita    78
  2  Ram     70
Roll 3: None
```

The roll number is the primary key, so each `UPDATE` and `DELETE` with `WHERE roll = ?` touches at most one student. The list is sorted by marks, largest first, because of `ORDER BY marks DESC`. After the deletion, the search for roll 3 finds nothing and `fetchone()` returns `None`.

All values go through `?` placeholders, never through an f-string. This prevents SQL injection, and names that contain a quote also work. The changes become permanent only with `conn.commit()`. To keep the data after the program ends, we would write a file name such as `"college.db"` instead of `":memory:"`.

**Q13.** Marking points: definition of transaction, commit and rollback (2 marks); table with a suitable constraint (1 mark); class with a connection and methods (3 marks); all-or-nothing booking (2 marks); output and explanation (2 marks).

Model answer: A transaction is a group of changes that must all happen or not happen at all. `commit()` makes the changes permanent. `rollback()` cancels every change since the last commit. A family of three wants three seats on the bus. Two seats are no use to them, so the three bookings form one transaction.

```python
# bus_booking.py - a group gets all its seats or none
import sqlite3

class BusBooking:
    def __init__(self, filename, seats):
        self.conn = sqlite3.connect(filename)
        self.conn.execute("""CREATE TABLE IF NOT EXISTS seats (
            number INTEGER PRIMARY KEY, passenger TEXT)""")
        if self.conn.execute("SELECT * FROM seats").fetchone() is None:
            self.conn.executemany("INSERT INTO seats VALUES (?, ?)",
                                  [(n, None) for n in range(1, seats + 1)])
        self.conn.commit()

    def book(self, names):
        try:
            with self.conn:
                for name in names:
                    row = self.conn.execute(
                        "SELECT number FROM seats WHERE passenger IS NULL "
                        "ORDER BY number").fetchone()
                    if row is None:
                        raise ValueError(f"no seat for {name}")
                    self.conn.execute(
                        "UPDATE seats SET passenger = ? WHERE number = ?",
                        (name, row[0]))
            print("Booked:", ", ".join(names))
        except (ValueError, sqlite3.Error) as e:
            print("Nothing booked:", e)

    def show(self):
        print(self.conn.execute(
            "SELECT * FROM seats ORDER BY number").fetchall())

    def close(self):
        self.conn.close()

bus = BusBooking(":memory:", 4)
bus.book(["Sita", "Ram"])
bus.book(["Hari", "Gita", "Maya"])
bus.show()
bus.book(["Hari", "Gita"])
bus.show()
bus.close()
```

```text
Booked: Sita, Ram
Nothing booked: no seat for Maya
[(1, 'Sita'), (2, 'Ram'), (3, None), (4, None)]
Booked: Hari, Gita
[(1, 'Sita'), (2, 'Ram'), (3, 'Hari'), (4, 'Gita')]
```

**Design.** The object keeps the connection in `self.conn`, so every method uses the same one. The table has one row for each seat. An empty seat has no passenger, which is `NULL` in SQL and `None` in Python. SQL tests for it with `IS NULL`; `= NULL` never matches. The seats are created only if the table is empty, so old bookings in a file are kept.

**How the data is protected.** `book()` puts the whole loop inside `with self.conn:`. For Sita and Ram, every step works, so the connection commits both seats. In the second call, Hari gets seat 3 and Gita gets seat 4, but nothing is left for Maya. The method raises a ValueError. The `with` block rolls back, so seats 3 and 4 are free again, and then the exception goes to the handler, which tells the user. The next `show()` proves it: two seats are still empty, and a smaller group can book them.

Without a transaction, Hari and Gita would keep seats that they do not want. `with self.conn:` does not close the connection, which is what we need here, because more bookings follow. The method `close()` does it at the end.

**Q14.** Marking points: (a) two reports and three more problems (5 marks); (b) corrected program with sample runs (3 marks); (c) statement and check (2 marks).

(a) The two reports:

- **Nothing is saved:** there is no `conn.commit()`. The insert is cancelled when the connection closes, although `Saved` is printed.
- **The second run crashes:** the table was created in the first run. `CREATE TABLE` without `IF NOT EXISTS` raises `OperationalError: table fines already exists`.

Any three more:

- **SQL injection:** the f-string puts the user's text into the SQL. The honest name `D'Souza` also breaks it with a syntax error.
- **No `WHERE`:** the `UPDATE` sets *every* fine to 0, not only Hari's.
- **No input check:** `abc` goes into the SQL and gives an `OperationalError`; -20 is accepted.
- **No error handling:** a user sees a traceback, and `conn.close()` is skipped.
- **No constraints:** the table accepts an empty name or a negative amount.

(b) The corrected program:

```python
# fines_fixed.py - add one fine safely and list all
import sqlite3
from contextlib import closing

name = input("Name: ").strip()
try:
    amount = int(input("Fine: "))
    with closing(sqlite3.connect("fines.db")) as conn:
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS fines (
                id     INTEGER PRIMARY KEY,
                name   TEXT NOT NULL CHECK (name <> ''),
                amount INTEGER NOT NULL CHECK (amount > 0))""")
            conn.execute("INSERT INTO fines (name, amount) VALUES (?, ?)",
                         (name, amount))
        print("Saved")
        for row in conn.execute("SELECT * FROM fines ORDER BY id"):
            print(row)
except ValueError:
    print("Not saved: the fine must be a whole number")
except sqlite3.IntegrityError as e:
    print("Not saved:", e)
except sqlite3.Error as e:
    print("Database problem:", e)
```

```text
Name: D'Souza
Fine: 50
Saved
(1, "D'Souza", 50)
```

```text
Name: Sita
Fine: abc
Not saved: the fine must be a whole number
```

```text
Name: Ram
Fine: -20
Not saved: CHECK constraint failed: amount > 0
```

If the user only presses Enter for the name, the program prints `Not saved: CHECK constraint failed: name <> ''`. `strip()` makes a name of spaces empty too, so it is also refused.

Delete the friend's old `fines.db` first: `IF NOT EXISTS` would keep her old table without the constraints.

(c) `amount` must be above 0 in the new table, so a paid fine is removed:

```text
cur = conn.execute("DELETE FROM fines WHERE name = ?", ("Hari",))
```

Then check `cur.rowcount`. If it is 0, print "No fine for Hari"; otherwise commit. If two people are called Hari, use the `id` in the `WHERE`, because only the primary key identifies one row.

## Further reading
- Charles Severance, *Python for Everybody: Exploring Data in Python 3*: the material on using databases and SQL, which also uses SQLite.
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the part on exceptions, for `try`, exception classes and context managers.
- The official documentation at docs.python.org: Library Reference, "sqlite3 — DB-API 2.0 interface for SQLite databases", especially the tutorial and "Transaction control"; and "contextlib" for `closing()`.
- The MySQL Connector/Python Developer Guide at dev.mysql.com: installation, `connect()` and `execute()`.
- The SQLite website, sqlite.org: the pages on data types and `CREATE TABLE`.
