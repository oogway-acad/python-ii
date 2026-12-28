"""Verify every code example, printed output and SQL line in Unit 6 (Python II) notes.

Code is read from unit-06.md itself, so the notes and this script cannot drift.
Everything runs in ONE temporary folder:

* `>>>` sessions are replayed and compared;
* python blocks are run; the text block(s) right after them are the expected
  output. Scripts that call input() get STDIN below, echoed as a terminal does;
* make_canteen.py is run again before every block that uses canteen.db, as the
  notes tell the student to do;
* ResourceWarning is shown, so a script that forgets close() fails (3.13+);
* every other text block must be listed in OTHER_TEXT and is checked in section 2.

mysql_items.py needs a MySQL server and is labelled "not run here" in the notes:
it is compiled, and its query is run on SQLite with ? in place of %s.

The script then runs itself again with FUTURE=1, where sqlite3.connect() uses
autocommit=False (recommended by the docs, future default). Output must be equal.

Run with Python 3.12+; the notes show Python 3.12 output.
"""
import code
import contextlib
import io
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

SELF = Path(__file__).resolve()
md = (SELF.parent / "unit-06.md").read_text(encoding="utf-8")
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m[1], textwrap.dedent(m[2]), m.start(), m.end()) for m in FENCE.finditer(md)]

FUTURE = os.environ.get("FUTURE") == "1"
_tmp = tempfile.TemporaryDirectory()
TMP = Path(_tmp.name).resolve()
os.chdir(TMP)
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
checked = {"repl": 0, "script": 0, "other_text": 0}

STDIN = {   # what the user types, one list per sample run
    "fines_fixed.py": [["D'Souza", "50"], ["Sita", "abc"], ["Ram", "-20"]],
}
SKIP = {"mysql_items.py", "fines_buggy.py"}      # checked in section 2
OTHER_TEXT = ("py -m pip install mysql-connector-python\n", "SELECT name, price   ",
              "SELECT name, stock FROM items WHERE stock < 20", "Exception\n  sqlite3.Error\n",
              'cur = conn.execute("DELETE FROM fines')

RUNNER = TMP / "_runner.py"
RUNNER.write_text(textwrap.dedent('''
    import builtins, functools, os, runpy, sqlite3, sys
    if os.environ.get("FUTURE") == "1":
        sqlite3.connect = functools.partial(sqlite3.connect, autocommit=False)
    _input = builtins.input
    def echo_input(prompt=""):
        s = _input(prompt)
        print(s)
        return s
    builtins.input = echo_input
    runpy.run_path(sys.argv[1], run_name="__main__")
'''), encoding="utf-8")


def source(name):
    hits = [b for l, b, *_ in blocks if l == "python" and b.startswith(f"# {name} ")]
    assert len(hits) == 1, (name, len(hits))
    return hits[0]


def run_script(src, name="check.py", typed=()):
    (TMP / name).write_text(src, encoding="utf-8")
    r = subprocess.run([sys.executable, "-W", "always::ResourceWarning", str(RUNNER), name],
                       input="".join(t + "\n" for t in typed), capture_output=True, text=True,
                       encoding="utf-8", cwd=TMP, env=ENV, timeout=20)
    return r.stdout, r.stderr, r.returncode


def output_of(src, typed=()):
    out, err, rc = run_script(src, typed=typed)
    assert rc == 0 and not err, err
    return out


def fresh():
    output_of(source("make_canteen.py"))


def replay(session):
    console = code.InteractiveConsole({"__name__": "__main__"})
    lines, i = session.rstrip("\n").splitlines(), 0
    while i < len(lines):
        assert lines[i].startswith((">>>", "...")), f"unexpected line in session: {lines[i]!r}"
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            console.push(lines[i][4:])
        i += 1
        exp = []
        while i < len(lines) and not lines[i].startswith((">>>", "...")):
            exp.append(lines[i])
            i += 1
        exp, act = "\n".join(exp).rstrip(), out.getvalue().rstrip()
        assert exp == act, f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"


# ---------- 1. Walk the blocks in document order -----------------------------
used, names = set(), []
for k, (lang, body, start, end) in enumerate(blocks):
    if k in used or lang == "mermaid":
        continue
    if lang == "text":
        assert body.startswith(OTHER_TEXT), f"text block not checked by any rule:\n{body}"
        checked["other_text"] += 1
        continue
    assert lang == "python", lang
    if '"canteen.db"' in body:
        fresh()
    if ">>> " in body:
        replay(body)
        checked["repl"] += 1
        continue
    name = re.match(r"# (\w+\.py) ", body)[1]
    names.append(name)
    assert Path(name).stem not in sys.stdlib_module_names, name
    if name in SKIP:
        continue
    assert ("input(" in body) == (name in STDIN), f"{name}: STDIN entry missing or not needed"
    for i, typed in enumerate(STDIN.get(name, [[]])):
        j = k + 1 + i
        assert blocks[j][0] == "text" and not md[blocks[j - 1][3]:blocks[j][2]].strip(), f"{name}: no output shown"
        used.add(j)
        expected = blocks[j][1]
        if name == "check_sqlite.py" and sys.version_info[:2] != (3, 12):
            expected = re.sub(r"[\d.]+", sqlite3.sqlite_version, expected)
        out, err, rc = run_script(body, name, typed)
        assert rc == 0 and not err, f"{name}: exit {rc}\n{err}"
        assert out == expected, f"{name} output mismatch:\n--- notes ---\n{expected}\n--- real ---\n{out}"
    checked["script"] += 1
assert checked["other_text"] == len(OTHER_TEXT), checked
assert len(names) == len(set(names)), "two scripts have one name"


# ---------- 2. Tables, prose and answers --------------------------------------
def error_of(sql, values=(), setup=()):
    conn = sqlite3.connect(":memory:")
    try:
        for s in setup:
            conn.execute(s)
        conn.execute(sql, values)
    except Exception as e:  # noqa: BLE001
        return e
    finally:
        conn.close()
    raise AssertionError(f"expected an error from {sql!r}")


def query(sql):
    fresh()
    conn = sqlite3.connect("canteen.db")
    try:
        return conn.execute(sql).fetchall()
    finally:
        conn.close()


# 6.1: the table is what make_canteen.py builds
rows = re.findall(r"^\| (\d) \| ([\w ]+) \| (\d+) \| (\d+) \|$", md, re.M)
assert [(int(a), b, int(c), int(d)) for a, b, c, d in rows] == query("SELECT * FROM items ORDER BY id")

# 6.2: file called sqlite3.py; MySQL listing compiles and its query is right
(TMP / "sub").mkdir()
(TMP / "sub" / "sqlite3.py").write_text("import sqlite3\nconn = sqlite3.connect('a.db')\n", encoding="utf-8")
r = subprocess.run([sys.executable, "sqlite3.py"], cwd=TMP / "sub", capture_output=True, text=True)
assert r.returncode and "AttributeError" in r.stderr and "has no attribute 'connect'" in r.stderr
v = subprocess.run([sys.executable, "-m", "sqlite3", "--version"], cwd=TMP, capture_output=True, text=True)
assert v.returncode == 0 and sqlite3.sqlite_version in v.stdout
my = source("mysql_items.py")
compile(my, "mysql_items.py", "exec")
assert "NOT RUN HERE" in my.splitlines()[0]
assert query(re.search(r'execute\("(.*?)"', my)[1].replace("%s", "100")) == [("Milk tea", 35), ("Samosa", 25)]
assert sqlite3.paramstyle == "qmark"

# 6.3: connect() creates a file without an error; first query then fails
c = sqlite3.connect("cateen.db")
assert Path("cateen.db").exists()
try:
    c.execute("SELECT * FROM items")
except sqlite3.OperationalError as e:
    assert str(e) == "no such table: items"
else:
    raise AssertionError
c.close()

# 6.4: types, relaxed INTEGER column, IF NOT EXISTS
T = "CREATE TABLE t (a INTEGER, b REAL, c TEXT, d BLOB, e TEXT)"
c = sqlite3.connect(":memory:")
c.execute(T)
c.execute("INSERT INTO t VALUES (?, ?, ?, ?, ?)", (5, 2.5, "नेपाल", b"\x00", None))
assert [type(x) for x in c.execute("SELECT * FROM t").fetchone()] == [int, float, str, bytes, type(None)]
c.execute("INSERT INTO t (a) VALUES ('35')")
c.execute("INSERT INTO t (a) VALUES ('abc')")
assert [r[0] for r in c.execute("SELECT a FROM t")] == [5, 35, "abc"]
c.execute(T.replace("TABLE t", "TABLE IF NOT EXISTS t"))
assert len(c.execute("SELECT * FROM t").fetchall()) == 3
assert c.execute("SELECT * FROM t").rowcount == -1
c.execute("CREATE TABLE n (a TEXT NOT NULL)")
c.execute("INSERT INTO n VALUES ('')")            # NOT NULL accepts ''
assert isinstance(error_of("INSERT INTO n VALUES ('')", (), ["CREATE TABLE n (a TEXT NOT NULL CHECK (a <> ''))"]),
                  sqlite3.IntegrityError)
assert c.execute("SELECT NULL = NULL").fetchone() == (None,)
c.close()
assert str(error_of("CREATE TABLE items (a)", (), ["CREATE TABLE items (a)"])) == "table items already exists"

# 6.5: query layout, tuple misconception, D'Souza, DELETE without WHERE, answers
layout = next(b for _, b, *_ in blocks if b.startswith("SELECT name, price   "))
assert query(" ".join(l[:27] for l in layout.splitlines())) == [("Samosa", 25), ("Milk tea", 35), ("Chowmein", 120)]
e = error_of("SELECT ?", ("Samosa"))
assert isinstance(e, sqlite3.ProgrammingError) and str(e) in md
assert "there are 8 supplied" in str(error_of("SELECT ?", ("Milk tea")))        # Q5
e = error_of("SELECT 1 WHERE 'a' = 'D'Souza'")
assert isinstance(e, sqlite3.OperationalError) and "syntax error" in str(e)
fresh()
c = sqlite3.connect("canteen.db")
assert c.execute("DELETE FROM items WHERE stock = 0").rowcount == 0
assert c.execute("DELETE FROM items").rowcount == 4
c.rollback()
c.close()

# 6.6: default is the old transaction control; DDL starts no transaction; a failed
# statement leaves earlier changes waiting; autocommit=False is always in a transaction
c = sqlite3.connect(":memory:")
assert c.autocommit == sqlite3.LEGACY_TRANSACTION_CONTROL
c.execute("CREATE TABLE t (a INTEGER UNIQUE)")
assert not c.in_transaction
c.execute("INSERT INTO t VALUES (1)")
assert c.in_transaction
with contextlib.suppress(sqlite3.IntegrityError):
    c.execute("INSERT INTO t VALUES (1)")
assert c.in_transaction and c.execute("SELECT * FROM t").fetchall() == [(1,)]
c.rollback()
assert not c.in_transaction and c.execute("SELECT * FROM t").fetchall() == []
c.close()
c = sqlite3.connect("ddl.db", autocommit=False)
assert c.in_transaction
c.execute("CREATE TABLE t (a)")
c.close()
c = sqlite3.connect("ddl.db")
assert c.execute("SELECT name FROM sqlite_master").fetchall() == []
c.close()
# without the rollback Ram keeps the 9000
src = source("transfer.py").replace("        conn.rollback()\n", "")
assert "('Sita', 1500), ('Ram', 9800)" in output_of(src)

# 6.7: family tree (every arrow), locked file, answers
tree = re.search(r"Figure 6\.7.*?```", md, re.S)[0]
label = dict(re.findall(r"(\w)\[([\w.]+)\]", tree))
arrows = re.findall(r"(\w)(?:\[[\w.]+\])? --> (\w)", tree)
cls = lambda n: Exception if n == "Exception" else getattr(sqlite3, n.removeprefix("sqlite3."))  # noqa: E731
assert len(arrows) == 5
for p, k in arrows:
    assert cls(label[k]).__base__ is cls(label[p]), (p, k)
text_tree = next(b for _, b, *_ in blocks if b.startswith("Exception\n")).split()
assert text_tree == [label[x] for x in "XEDIOP"], text_tree
a, b = sqlite3.connect("lock.db"), sqlite3.connect("lock.db", timeout=0.05)
a.execute("CREATE TABLE t (a)")
a.execute("INSERT INTO t VALUES (1)")
try:
    b.execute("INSERT INTO t VALUES (2)")
except sqlite3.OperationalError as e:
    assert str(e) == "database is locked"
else:
    raise AssertionError
a.close(), b.close()
assert isinstance(error_of("DELETE FORM items"), sqlite3.OperationalError)
fresh()
src = source("add_item.py").replace("except sqlite3.IntegrityError as e:", "except sqlite3.Error as e:")
src = src.replace('print("Not allowed:", e)', 'print("Database problem:", e)')
assert "Database problem: UNIQUE" in output_of(src)

# Q3
sql = next(b for _, b, *_ in blocks if b.startswith("SELECT name, stock FROM items WHERE"))
assert query(sql) == [("Chowmein", 15)]
# Q10: a line without a comma is a ValueError
src = source("load_class.py").replace("Ram,absent", "Ram")
assert "bad.csv not loaded: not enough values to unpack" in output_of(src)
# Q14: the friend's two reports, the other problems, and the DELETE in (c)
buggy = source("fines_buggy.py")
Path("fines.db").unlink()
if not FUTURE:          # with autocommit=False even her table is lost
    assert output_of(buggy, ["Sita", "50"]).endswith("Saved\n")
    c = sqlite3.connect("fines.db")
    assert c.execute("SELECT * FROM fines").fetchall() == []
    c.close()
    out, err, rc = run_script(buggy, typed=["Sita", "50"])
    assert rc and "OperationalError: table fines already exists" in err
for typed in (["D'Souza", "50"], ["Sita", "abc"]):
    Path("fines.db").unlink(missing_ok=True)
    out, err, rc = run_script(buggy, typed=typed)
    assert rc and "sqlite3.OperationalError" in err, err
Path("fines.db").unlink()
assert output_of(source("fines_fixed.py"), ["Hari", "50"]).endswith("Saved\n(1, 'Hari', 50)\n")
for blank in ("", "   "):      # an empty name is refused and nothing is stored
    out = output_of(source("fines_fixed.py"), [blank, "50"])
    assert out.endswith("Not saved: CHECK constraint failed: name <> ''\n"), out
    assert "`Not saved: CHECK constraint failed: name <> ''`" in md
c = sqlite3.connect("fines.db")
assert c.execute("SELECT name FROM fines").fetchall() == [("Hari",)]
c.close()
ns = {"conn": sqlite3.connect("fines.db")}
exec(next(b for _, b, *_ in blocks if b.startswith('cur = conn.execute("DELETE FROM fines')), ns)
assert ns["cur"].rowcount == 1
ns["conn"].close()

assert "[verify]" not in md
print(f"unit-06.verify.py ({sys.version.split()[0]}, SQLite {sqlite3.sqlite_version}, "
      f"{'autocommit=False' if FUTURE else 'default'}): all checks passed {checked}")
os.chdir(SELF.parent)      # Windows cannot delete the current folder
if not FUTURE:
    sys.stdout.flush()
    sys.exit(subprocess.run([sys.executable, str(SELF)], env=dict(os.environ, FUTURE="1")).returncode)
