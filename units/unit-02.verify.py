"""Verify every code example and printed output in Unit 2 (Python II) notes.

Code is read from unit-02.md itself, so the notes and this script cannot drift:

* every script block (`# name.py` first line) followed by a `text` block is
  saved in one temp folder and run; its output is compared exactly. If the
  output ends in an error, the output before the error, the error line and
  the line numbers are compared;
* every `>>>` session is replayed in a fresh interactive console (for errors
  only the last line is compared, because tracebacks differ between versions).
  Sessions can import the modules the notes save (canteen.py);
* section 3 checks prose, tables and answers that are not in a runnable block;
* every python/text block must be checked, or the script fails.

Run with any Python 3.12+; the notes show Python 3.12 output.
"""
import code
import contextlib
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).parent
md = (HERE / "unit-02.md").read_text(encoding="utf-8")
assert not re.search(r"^[ \t]+```", md, re.M), "code fences must start at the left edge"
blocks = re.findall(r"^```(\w*)\n(.*?)^```", md, re.S | re.M)
_tmp = tempfile.TemporaryDirectory()
TMP = Path(_tmp.name)
done = set()
checked = {"repl": 0, "script": 0}


def run_script(src, name="snippet.py"):
    (TMP / name).write_text(src, encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", name], capture_output=True,
                       text=True, cwd=TMP, timeout=20)
    return r.stdout, r.stderr, r.returncode


# ---------- 1. Scripts and their output -------------------------------------
names = [m.group(1) for _, b in blocks if (m := re.match(r"# (\w+\.py)", b))]
assert len(names) == len(set(names)), "two examples share a file name"
clash = [n for n in names if n[:-3] in sys.stdlib_module_names]
assert not clash, f"examples named after standard-library modules: {clash}"

for k, (lang, body) in enumerate(blocks[:-1]):
    m = re.match(r"# (\w+\.py)", body)
    if lang != "python" or not m or blocks[k + 1][0] != "text":
        continue
    name, expected = m.group(1), blocks[k + 1][1]
    out, err, rc = run_script(body, name)
    tb = expected.find("Traceback (most recent call last):")
    if tb >= 0:
        assert rc != 0 and out == expected[:tb], f"{name}:\n{out}\n{err}"
        assert err.rstrip().splitlines()[-1] == expected.rstrip().splitlines()[-1], err
        lines = [re.findall(re.escape(name) + r'", line (\d+)', t) for t in (expected, err)]
        assert lines[0] == lines[1] != [], (name, lines)
    else:
        assert rc == 0, f"{name} failed:\n{err}"
        assert out == expected, f"{name}:\n--- notes ---\n{expected}\n--- real ---\n{out}"
    done |= {k, k + 1}
    checked["script"] += 1


# ---------- 2. Replay every >>> session -------------------------------------
sys.path.insert(0, str(TMP))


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
    if exp.startswith("Traceback"):
        last = act.splitlines()[-1] if act else ""
        if sys.version_info >= (3, 15):      # 3.15 adds this hint; the notes say so
            last = last.removesuffix(". Did you mean: 'canteen'?")
        return exp.splitlines()[-1] == last
    return exp == act


for k, (lang, body) in enumerate(blocks):
    if ">>> " in body:
        for exp, act in replay(body):
            assert same(exp, act), f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"
        checked["repl"] += 1
        done.add(k)


# ---------- 3. Explicit checks: prose, tables, answers ----------------------
def index_of(lang, startswith):
    hits = [k for k, (l, b) in enumerate(blocks) if l == lang and b.startswith(startswith)]
    assert len(hits) == 1, (startswith, hits)
    return hits[0]


def source(name):
    return blocks[index_of("python", f"# {name}")][1]


def last_error(src):
    out, err, rc = run_script(src, "check.py")
    assert rc != 0, f"expected an error, got {out!r}"
    return err.rstrip().splitlines()[-1]


def output_of(src):
    out, err, rc = run_script(src, "check.py")
    assert rc == 0, err
    return out


def replace_once(src, old, new):
    assert src.count(old) == 1, (old, src.count(old))
    return src.replace(old, new)


# 2.3: self.total += 1 leaves Member.total at 0 and every number at 0
assert output_of(replace_once(source("member.py"), "Member.total += 1", "self.total += 1")) == \
    "0 Sita\n0 Ram\n0 Gita\nMembers: 0\n"
# 2.3 check 1
assert last_error("class B:\n    def __init__(self, title):\n        title = title\nB('x').title").startswith(
    "AttributeError: 'B' object has no attribute 'title'")
# 2.4: default text, check 1 and 2
assert re.match(r"<__main__\.Cup object at 0x[0-9a-fA-F]+>\n$", output_of("class Cup: pass\nprint(Cup())"))
w = source("wallet.py")
assert output_of(w + "Wallet.deposit(ram, 500)\nprint(ram)").endswith("Ram: Rs 820.00\n")
assert last_error(replace_once(w, "self.balance -= amount", "balance -= amount")).startswith("UnboundLocalError")
assert output_of(w + "ram.deposit(-500)\nprint(ram)").endswith("Ram: Rs -180.00\n")
assert output_of("class Wallet:\n    def __init__(self): self.__balance = 5\n    @classmethod\n    def c(cls): return cls\n"
                 "    @staticmethod\n    def s(): return 7\n"
                 "x = Wallet()\nprint(x._Wallet__balance, x.c() is Wallet, x.s())") == "5 True 7\n"
# 2.5 check 3: without Student.introduce the parent's version runs
p = source("people.py")
cut = p.index("    def introduce(self):                     # override, but")
assert output_of(p[:cut] + p[p.index("class Teacher"):]).startswith("I am Sita\n")
# 2.6: prose claims, check 1 and 2
pay = source("payments.py")
assert last_error(pay + 'checkout("cash", 500)\n') == "AttributeError: 'str' object has no attribute 'name'"
assert output_of(pay + 'class B:\n    name = "Bank transfer"\n    def fee(self, a): return 10\ncheckout(B(), 500)\n'
                 ).endswith("Bank transferRs 510.00\n")
assert output_of("class M: pass\nprint(M() == M())") == "False\n"
assert output_of("class P:\n    def __len__(self): return 3\nprint(len(P()))") == "3\n"
# 2.7: every edge of Figure 2.9, and the order of except lines
fig = re.search(r"Figure 2\.9.*?```", md, re.S).group(0)
ids = dict(re.findall(r"(\w+)\[(\w+)\]", fig))
edges = [(a, b) for line in fig.splitlines() if "-->" in line
         for parts in [re.findall(r"(?:^|-->)\s*(\w+)", line)] for a, b in zip(parts, parts[1:])]
assert len(edges) == 14, edges
import builtins  # noqa: E402
for a, b in edges:
    assert getattr(builtins, ids[b]).__bases__ == (getattr(builtins, ids[a]),), (a, b)
we = source("wallet_errors.py")
low = '    except LowBalance as e:\n        print("Please add Rs", e.short)\n'
gen = '    except WalletError as e:\n        print("Wallet problem:", e)\n'
swapped = replace_once(we, low + gen, gen + low).rsplit("print(pay", 1)[0]
assert output_of(swapped).endswith("Wallet problem: need Rs 180, have Rs 100\n")
# 2.8 check 1
it = iter("tea")
assert [next(it), next(it), next(it)] == ["t", "e", "a"] and next(it, "end") == "end"
z = zip([1], [2])
assert iter(z) is z and not hasattr([], "__next__")
assert next(iter([1, 2])) == 1
# 2.9 checks
assert output_of("def c(s):\n    while s > 0:\n        yield s\n        s -= 1\n"
                 "g = c(3)\nprint(list(g), list(g))") == "[3, 2, 1] []\n"
assert type(x for x in [1, 2]).__name__ == "generator"
assert 4 + 16 + 36 + 64 + 100 == 220
# 2.11: a function can change a list inside a tuple
pair = (["momo"], 2)
(lambda t: t[0].append("tea"))(pair)
assert pair == (["momo", "tea"], 2)
# 2.11: len's signature, call table and check 1
import inspect  # noqa: E402
assert str(inspect.signature(len)) == "(obj, /)"


def ok(src):
    try:
        exec(src, {})
    except TypeError:
        return False
    return True


calls = {"def f(a, /): pass": ("f(1)", "f(a=1)"), "def f(*, a): pass": ("f(a=1)", "f(1)")}
for d, (good, bad) in calls.items():
    assert ok(f"{d}\n{good}") and not ok(f"{d}\n{bad}")
for c in ("f()", "f(1)", "f(a=1)"):
    assert ok(f"def f(a=5): pass\n{c}")
d = "def f(a, /, b, *, c): pass\n"
assert [ok(d + c) for c in ("f(1, 2, c=3)", "f(1, b=2, c=3)", "f(a=1, b=2, c=3)")] == [True, True, False]
assert last_error(source("ticket.py") + 'ticket("Patan", 2)') == \
    "TypeError: ticket() takes 1 positional argument but 2 were given"
# 2.12: checks, misconception, table arithmetic
ns = {}
exec("def f(a, *args, **kwargs): return a, args, kwargs", ns)
assert ns["f"](1, 2, 3, x=4) == (1, (2, 3), {"x": 4}) and ns["f"](0, [180, 35])[1] == ([180, 35],)
assert output_of("nums = [4, 9, 2]\nprint(*nums)\nprint(nums)") == "4 9 2\n[4, 9, 2]\n"
assert last_error(source("mark_sheet.py") + 'mark_sheet("Anil")').startswith("ZeroDivisionError")
assert round(227 / 300 * 100, 1) == 75.7
# 2.13: puzzle.py (its output is in the answers), checks and table
k = index_of("python", "# puzzle.py")
j = index_of("text", "30 1")
assert output_of(blocks[k][1]) == blocks[j][1]
done |= {k, j}
assert last_error("sum = 0\nsum([1, 2])").startswith("TypeError: 'int' object is not callable")
step = "def m():\n    count = 0\n    def step():\n        count += 1\n        return count\n    return step\nm()()"
assert last_error(step).startswith("UnboundLocalError")
assert last_error("def f():\n    nonlocal x\n    x = 1").startswith("SyntaxError")
assert output_of("def f():\n    global x\n    x = 5\nf()\nprint(x)") == "5\n"
assert output_of("for i in range(3): pass\nprint(i)") == "2\n"
assert last_error("class A:\n    total = 1\n    def f(self): return total\nA().f()").startswith("NameError")
# 2.14: without the if, sale.py prints the test lines first; check 2; shadowing
real = (TMP / "canteen.py").read_text(encoding="utf-8")
(TMP / "canteen.py").write_text(replace_once(real, 'if __name__ == "__main__":', "if True:"), encoding="utf-8")
assert output_of(source("sale.py")) == "Testing canteen.py\nTrue\nSubtotal: 250\nWith VAT: 282.5\n"
(TMP / "canteen.py").write_text(real, encoding="utf-8")
assert last_error("from canteen import menu\nprint(canteen.VAT)").startswith("NameError")
assert last_error("import canteen.py").startswith("ModuleNotFoundError")
(TMP / "random.py").write_text("print('my file')\n", encoding="utf-8")
assert output_of("import random") == "my file\n"
(TMP / "random.py").unlink()
# Q6
exec("def f(a, *b, c=0, **d): return a, b, c, d", ns)
assert ns["f"](5, 6, 7, c=1, e=2) == (5, (6, 7), 1, {"e": 2})
# Q15: the three bugs appear in the order the answer says
k = index_of("python", "# hostel.py")
bug = blocks[k][1]
assert last_error(bug) == "TypeError: Room.add() takes 1 positional argument but 2 were given"
s1 = replace_once(bug, "def add(name)", "def add(self, name)")
assert last_error(s1).startswith("AttributeError: 'Room' object has no attribute 'beds'")
assert output_of(replace_once(s1, "        beds = beds", "        self.beds = beds")) == "['Ram']\n"
done.add(k)

# ---------- 4. Nothing left unchecked ---------------------------------------
unchecked = [(k, l, b.splitlines()[0]) for k, (l, b) in enumerate(blocks)
             if l in ("python", "text") and k not in done]
assert not unchecked, f"code blocks not verified: {unchecked}"
assert md.count("[verify]") == 0

print(f"unit-02.verify.py ({sys.version.split()[0]}): all checks passed {checked}")
