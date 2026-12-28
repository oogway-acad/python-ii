"""Verify every code example and printed output in Unit 4 (Python II) notes.

Code is read from unit-04.md itself, so the notes and this script cannot drift:

* every block with a `>>>` session is replayed in a fresh interactive console
  and compared with the notes (for errors only the last line is compared,
  because the "File ..." and "~~~^^^" lines differ between versions);
* every script block (`# name.py` first line) followed by `text` block(s) is
  run and its output compared exactly.  If the output ends in an error, the output before the error, the
  error line and the line number are compared;
* section 3 checks prose, tables and answers that are not in a runnable block;
* every python/text block must be checked, or the script fails.

Run with any Python 3.10+; the notes show Python 3.12 output.
"""
import code
import contextlib
import io
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-04.md").read_text(encoding="utf-8")
blocks = re.findall(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M)
blocks = [(lang, textwrap.dedent(body)) for lang, body in blocks]
TMP = Path(tempfile.mkdtemp())
done = set()
checked = {"repl": 0, "script": 0, "sample_run": 0}

STDIN = {}   # no program in this unit calls input()

RUNNER = TMP / "_runner.py"
RUNNER.write_text(textwrap.dedent('''
    import builtins, runpy, sys
    _input = builtins.input
    def echo_input(prompt=""):
        s = _input(prompt)
        sys.stdout.write(s + "\\n")   # show what the user typed, as a terminal does
        return s
    builtins.input = echo_input
    runpy.run_path(sys.argv[1], run_name="__main__")
'''))


def run_script(src, name="snippet.py", stdin=""):
    f = TMP / name
    f.write_text(src)
    r = subprocess.run([sys.executable, str(RUNNER), str(f)], input=stdin,
                       capture_output=True, text=True, cwd=TMP)
    return r.stdout, r.stderr, r.returncode


# ---------- 1. Replay every >>> session -------------------------------------
def replay(session):
    console = code.InteractiveConsole({"__name__": "__main__"})
    pairs, lines, i = [], session.rstrip("\n").splitlines(), 0
    while i < len(lines):
        line = lines[i]
        assert line.startswith((">>>", "...")), f"unexpected line in session: {line!r}"
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            console.push(line[4:])
        i += 1
        exp = []
        while i < len(lines) and not lines[i].startswith((">>>", "...")):
            exp.append(lines[i])
            i += 1
        if out.getvalue() or exp:
            pairs.append(("\n".join(exp), out.getvalue()))
    return pairs


def same(expected, actual):
    exp, act = expected.rstrip(), actual.rstrip()
    if exp.startswith("Traceback") or exp.startswith("  File"):
        return exp.splitlines()[-1] == act.splitlines()[-1]
    return exp == act


for k, (lang, body) in enumerate(blocks):
    if ">>> " in body:
        for exp, act in replay(body):
            assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
        checked["repl"] += 1
        done.add(k)


# ---------- 2. Scripts and their output / sample runs -----------------------
def compare_run(script, transcript, name, typed):
    out, err, rc = run_script(script, name, "".join(t + "\n" for t in typed))
    m = re.search(r"^(Traceback \(most recent call last\):|  File \")", transcript, re.M)
    if m:
        before, tb = transcript[:m.start()], transcript[m.start():]
        assert rc != 0, f"{name}: notes show an error but the script ran fine"
        assert out == before, f"{name}: output before the error differs:\n{before!r}\n{out!r}"
        assert err.rstrip().splitlines()[-1] == tb.rstrip().splitlines()[-1], err
        exp_line = re.findall(r'File "[^"]*", line (\d+)', tb)
        real_line = re.findall(re.escape(name) + r'", line (\d+)', err)
        assert exp_line[-1:] == real_line[-1:], (name, exp_line, real_line)
        assert f'File "{name}"' in tb, f"{name}: traceback should name the file"
    else:
        assert rc == 0, f"{name} failed:\n{err}"
        assert out == transcript, f"{name} output mismatch:\n--- notes ---\n{transcript}\n--- real ---\n{out}"


for k, (lang, body) in enumerate(blocks):
    if lang != "python" or ">>> " in body:
        continue
    m = re.match(r"# (\w+\.py)", body)
    if not m:
        continue
    name = m.group(1)
    runs = []
    j = k + 1
    while j < len(blocks) and blocks[j][0] == "text" and (not runs or name in STDIN):
        runs.append(j)  # only input() programs have several sample runs
        j += 1
    if not runs:
        continue  # checked explicitly in section 3
    typed_runs = STDIN.get(name, [[]] * len(runs))
    assert ("input(" in body) == (name in STDIN), f"{name}: STDIN entry missing or not needed"
    assert len(typed_runs) == len(runs), f"{name}: {len(runs)} sample runs, {len(typed_runs)} STDIN entries"
    for j, typed in zip(runs, typed_runs):
        compare_run(body, blocks[j][1], name, typed)
        done.add(j)
    done.add(k)
    checked["script"] += 1
    checked["sample_run"] += len(runs) if "input(" in body else 0


# ---------- 3. Explicit checks: prose, tables, answers ----------------------
from collections import (ChainMap, Counter, OrderedDict, UserDict, UserList,  # noqa: E402
                         UserString, defaultdict, deque, namedtuple)
from operator import itemgetter  # noqa: E402


def block_index(lang, startswith):
    hits = [k for k, (l, b) in enumerate(blocks) if l == lang and b.startswith(startswith)]
    assert len(hits) == 1, (startswith, hits)
    return hits[0]


def said(expr, result, ns=None):
    """expr evaluates to result, and both are printed in the notes."""
    value = eval(expr, globals(), ns or {})
    assert repr(value) == result, (expr, value, result)
    assert f"`{expr}`" in md, f"expression not in notes: {expr}"
    assert f"`{result}`" in md, f"result not in notes: {result}"


def error_of(src):
    try:
        exec(compile(src, "<check>", "exec"), {})
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"
    raise AssertionError(f"expected an error from {src!r}")


# Before you start
said("[n * n for n in range(1, 6)]", "[1, 4, 9, 16, 25]")
# 4.1
said("[n * 10 for n in range(6) if n % 2 == 1]", "[10, 30, 50]")
said("[round(p * 1.13, 2) for p in prices if p > 50]", "[169.5, 203.4, 67.8]", {"prices": [150, 35, 180, 60]})
assert error_of("marks = [1]\n[m if m >= 40 for m in marks]").startswith("SyntaxError: expected 'else'")
assert error_of("[m for m in [1] if m > 0 else 2]").startswith("SyntaxError")
assert not "78.5".isdigit()
assert error_of('int("abs")').startswith("ValueError")
# 4.2
said("[[x, x + 1] for x in (1, 5)]", "[[1, 2], [5, 6]]")
said("[y for x in (1, 5) for y in (x, x + 1)]", "[1, 2, 5, 6]")
assert error_of("table = [[1]]\n[n for n in row for row in table]") == "NameError: name 'row' is not defined"
week = [[4, 0, 6], [5, 5, 0]]
said("[n for w in week for n in w if n > 0]", "[4, 6, 5, 5]", {"week": week})
said("[[n * 2 for n in w] for w in week]", "[[8, 0, 12], [10, 10, 0]]", {"week": week})
star = "assert [*row for row in [[1, 2], [3]]] == [1, 2, 3]"
if sys.version_info >= (3, 15):
    exec(star)
else:
    assert error_of(star).startswith("SyntaxError")
# 4.3
said('{p: i for i, p in {"tea": 35, "coffee": 35}.items()}', "{35: 'coffee'}")
said("{n: n ** 3 for n in range(1, 5)}", "{1: 1, 2: 8, 3: 27, 4: 64}")
said("{name: m + 2 for name, m in marks.items() if m >= 40}", "{'Sita': 80, 'Gita': 93}",
     {"marks": {"Sita": 78, "Hari": 35, "Gita": 91}})


# 4.4
def lend(book, card=[]):
    card.append(book)
    return card


lend("Python"), lend("Physics")
assert lend("Maths", []) == ["Maths"]


def lend_or(book, card=None):
    card = card or []
    card.append(book)
    return card


my_card = []
lend_or("Python", my_card)
assert my_card == []
lend("Python", my_card)
assert my_card == ["Python"]

# 4.5
merge_src = blocks[block_index("python", "# merge_menus.py")][1]
assert error_of(merge_src.split("food =")[0] + "merge([{'a': 1}])").startswith("AttributeError: 'list' object")
# 4.6
assert [1, 2].sort(reverse=True) is None
assert sorted(["tea", "momo", "bread", "apple"], key=lambda w: (-len(w), w)) == ["apple", "bread", "momo", "tea"]
sales = [("momo", 40), ("tea", 90), ("lassi", 40)]
assert sorted(sales, key=itemgetter(1, 0), reverse=True) == [("tea", 90), ("momo", 40), ("lassi", 40)]
assert sorted([{"marks": 5}, {"marks": 2}], key=itemgetter("marks"))[0] == {"marks": 2}
assert error_of('-"BCA"').startswith("TypeError")
# 4.7
Order = namedtuple("Order", ["item", "qty", "price"], defaults=[0])
try:
    Order("momo", 3).qty = 4
except AttributeError as e:
    assert str(e) == "can't set attribute"
else:
    raise AssertionError("namedtuple was changed")
Point, Size = namedtuple("Point", "x y"), namedtuple("Size", "w h")
assert Point(2, 3) == Size(2, 3)
# 4.8
d = deque([1, 2, 3], maxlen=3)
d.append(4)
assert list(d) == [2, 3, 4]
d.appendleft(9)
assert list(d) == [9, 2, 3]
assert error_of("from collections import deque\ndeque().popleft()") == "IndexError: pop from an empty deque"
assert error_of("from collections import deque\ndeque([1, 2])[0:2]").startswith("TypeError")
# 4.9
defaults, user = {"font": 12, "theme": "light"}, {"theme": "dark"}
settings = ChainMap(user, defaults)
del settings["theme"]
assert settings["theme"] == "light" and user == {}
try:
    del settings["font"]
except KeyError:
    assert settings["font"] == 12
else:
    raise AssertionError("deleted from the second map")
assert {"a": 1} | {"a": 2} == {**{"a": 1}, **{"a": 2}} == {"a": 2}
m1, m2 = {"a": 1}, {"a": 5, "b": 2}          # Q6
ChainMap(m1, m2)["b"] = 9
assert m1 == {"a": 1, "b": 9} and m2 == {"a": 5, "b": 2}
# 4.10
assert Counter("momo tea momo")["m"] == 4 and Counter("momo tea momo".split())["momo"] == 2
assert issubclass(Counter, dict) and Counter([1, 1, 2])[3] == 0
assert Counter(tea=2) - Counter(tea=5) == Counter()
assert repr(Counter(tea=5) - Counter(tea=2)) == "Counter({'tea': 3})"
said('Counter("pokhara").most_common(1)', "[('a', 2)]")
# 4.11
od = OrderedDict(a=1, b=2, c=3)
od.move_to_end("c", last=False)
assert list(od) == ["c", "a", "b"] and od.popitem() == ("b", 2)
k = block_index("python", "# recent_items.py")
no_move = "\n".join(l for l in blocks[k][1].splitlines() if "move_to_end" not in l)
out, err, rc = run_script(no_move, "no_move.py")
assert rc == 0 and out.splitlines()[-1] == "['bag', 'shoes', 'watch']" and "`['bag', 'shoes', 'watch']`" in md
assert not hasattr(dict, "move_to_end") and error_of("dict(a=1).popitem(last=False)").startswith("TypeError")
# 4.12
msg = "TypeError: first argument must be callable or None"
assert error_of("from collections import defaultdict\ndefaultdict(0)") == msg and f"`{msg}`" in md
assert error_of("from collections import defaultdict\ndefaultdict(list())") == msg
dd = defaultdict(int)
assert dd.get("x") is None and "x" not in dd and dd["x"] == 0 and "x" in dd
assert defaultdict(lambda: 100)["x"] == 100


# 4.13 - 4.15
class PriceDict(dict):
    def __setitem__(self, item, price):
        if price < 0:
            raise ValueError
        super().__setitem__(item, price)


p = PriceDict()
p.update(x=-1), p.setdefault("y", -1)
assert p == {"x": -1, "y": -1}
try:
    p["z"] = -1
except ValueError:
    pass
else:
    raise AssertionError("not checked")


class Price(UserDict):
    def __setitem__(self, item, price):
        if price < 0:
            raise ValueError
        super().__setitem__(item, price)


for act in (lambda: Price(x=-1), lambda: Price().update(x=-1), lambda: Price().setdefault("x", -1)):
    try:
        act()
    except ValueError:
        continue
    raise AssertionError("UserDict bypassed __setitem__")
assert not isinstance(Price(), dict)
assert error_of("from collections import UserDict\nclass D(UserDict):\n    def __setitem__(self, k, v):\n"
                "        self[k] = v\nD(a=1)").startswith("RecursionError")
lower_src = blocks[block_index("python", "# lower_dict.py")][1]
assert error_of(lower_src.replace("print(menu)", "menu['MOMO']")).startswith("KeyError")


class ListSub(list):
    def average(self):
        return 0


class Marks(UserList):
    def insert(self, i, x):
        raise ValueError

    def __setitem__(self, i, x):
        raise ValueError


assert type(ListSub([1, 2])[1:]) is list and type(ListSub([1]) + [2]) is list
assert type(Marks([1, 2])[1:]) is Marks and type(Marks([1]) + [2]) is Marks
mk = Marks([1])
mk.append(2)                 # goes straight to self.data
mk.extend([3])
mk += [4]
assert mk == [1, 2, 3, 4] and type(mk) is Marks


class Name(UserString):
    pass


class StrSub(str):
    pass


assert type(StrSub("a").title()) is str and type(Name("a").title()) is Name
assert all(type(x) is Name for x in (Name("a b").upper(), Name("a b").replace("a", "c"), Name("a b")[:1]))
assert all(type(x) is str for x in Name("sita rai").split() + list(Name("a b").partition(" ")))
assert error_of("from collections import UserString\n', '.join([UserString('a'), 'Hari'])").startswith("TypeError")

class BestMarks(UserList):
    def best(self):
        return max(self.data)


assert BestMarks([60, 70, 80, 90])[:2].best() == 70

# Q2, Q3 and the Q13 data
said("[n for row in [[1, 2], [3], [4, 5]] for n in row if n % 2 == 1]", "[1, 3, 5]")
k = block_index("python", "def tag(")
out, err, rc = run_script(blocks[k][1], "tag_trap.py")
j = block_index("text", "1 2\n")
assert rc == 0 and out == blocks[j][1]
done |= {j}
j = block_index("text", "Sita,momo,180")
report = blocks[block_index("python", "# canteen_report.py")][1]
assert re.findall(r'"(\w+,[\w,]+)"', report) == blocks[j][1].split()
done.add(j)
done.add(k)
out, err, rc = run_script(report + 'spent["Ram"] > 0\nprint("Ram" in spent)\n', "q13c.py")
assert rc == 0 and out.endswith("True\n")

# ---------- 4. Nothing left unchecked ---------------------------------------
unchecked = [(k, l, b.splitlines()[0]) for k, (l, b) in enumerate(blocks)
             if l in ("python", "text") and k not in done]
assert not unchecked, f"code blocks not verified: {unchecked}"
assert md.count("[verify]") == 0

print(f"unit-04.verify.py ({sys.version.split()[0]}): all checks passed {checked}")
