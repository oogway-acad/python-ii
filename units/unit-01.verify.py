"""Verify every code example and printed output in Unit 1 (Python II) notes.

Code is read from unit-01.md itself, so the notes and this script cannot drift:

* every block with a `>>>` session is replayed in a fresh interactive console
  and compared with the notes (for errors only the last line is compared,
  because the "File ..." and "~~~^^^" lines differ between versions);
* every script block (`# name.py` first line) followed by `text` block(s) is
  run and its output compared exactly. Scripts that call input() get their
  typed values from STDIN below, and the typed text is echoed as a terminal
  shows it. If the output ends in an error, the output before the error, the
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
md = (HERE / "unit-01.md").read_text()
blocks = re.findall(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M)
blocks = [(lang, textwrap.dedent(body)) for lang, body in blocks]
TMP = Path(tempfile.mkdtemp())
done = set()
checked = {"repl": 0, "script": 0, "sample_run": 0}

# what the user types in each sample run, in the order the runs appear
STDIN = {
    "rect.py": [["4.5 3"]],
    "courier.py": [["3.5"], ["8"]],
    "atm_pin.py": [["1111", "4321"], ["1111", "1234", "9999"]],
    "id_card.py": [["  ram bahadur THAPA ", "9841234567"]],
    "mess_bill_fixed.py": [["Ram", "28"]],
    "days_check.py": [["-3", "28"]],
}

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
def block_index(lang, startswith):
    hits = [k for k, (l, b) in enumerate(blocks) if l == lang and b.startswith(startswith)]
    assert len(hits) == 1, (startswith, hits)
    return hits[0]


def output_of(src, stdin=""):
    out, err, rc = run_script(src, "check.py", stdin)
    assert rc == 0, err
    return out


def error_of(src):
    try:
        exec(compile(src, "<check>", "exec"), {})
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"
    raise AssertionError(f"expected an error from {src!r}")


# 1.1 check answers: a missing colon is a SyntaxError; 10 / 0 a runtime error
assert error_of("x = 5\nif x > 3\n    print(x)\n") == "SyntaxError: expected ':' (<check>, line 2)"
assert error_of("print(10 / 0)").startswith("ZeroDivisionError")

# 1.2 table, check answers and try
assert type({}) is dict and type(set()) is set and (5) == 5 and type((5,)) is tuple
assert len({3, 3, 4, 4, 4}) == 2
assert 180 + 35 + 35 == 250

# 1.3 index table, check answers, try, Q1-Q3
city = "Pokhara"
assert [city.index(c) for c in "Pokh"] == [0, 1, 2, 3] and city[-7] == "P" and city[-1] == "a"
assert "| Character | P | o | k | h | a | r | a |" in md
s = "Kathmandu"
assert s[4:] == s[-5:] == "mandu" and "`s[4:]` and `s[-5:]`" in md
assert "a,b,,c".split(",") == ["a", "b", "", "c"]
phone = "9841234567"
assert phone[:2] + "*" * 6 + phone[-2:] == "98******67"
assert error_of('s = "momo"\ns[0] = "M"') == "TypeError: 'str' object does not support item assignment"
s = "momo"
assert "M" + s[1:] == "Momo"
s = "Biratnagar"
assert (s[2:5], s[-3:], s[::3], s[::-1][:3]) == ("rat", "gar", "Baar", "rag")
assert '`s[2:5]` is `"rat"`; `s[-3:]` is `"gar"`; `s[::3]` is `"Baar"` (indexes 0, 3, 6, 9); `s[::-1][:3]` is `"rag"`' in md
assert "chowmein".find("x") == -1 and error_of('"chowmein".index("x")') == "ValueError: substring not found"

# 1.4 check answers
assert output_of('print("x", "y", sep="", end="!")\nprint("z")\n') == "xy!z\n"
# Python 3.14+ adds ", got 3" to this message; the notes keep 3.12's and mention the change
msg = "ValueError: too many values to unpack (expected 2" + (", got 3)" if sys.version_info >= (3, 14) else ")")
assert error_of('a, b = "4 5 6".split()') == msg
assert "`too many values to unpack (expected 2)`; Python 3.14 and newer add `, got 3`" in md
assert error_of('print("Total: Rs " + 540)') == 'TypeError: can only concatenate str (not "int") to str'
assert error_of('input_value = "25"\ninput_value + 1') == 'TypeError: can only concatenate str (not "int") to str'

# 1.5 format-spec table (every row is evaluated) and prose claims
rows = re.findall(r'^\| `[^`]+` \| [^|]+ \| `(f"[^`]+")` \| `([^`]+)` \|$', md, re.M)
assert len(rows) == 7, rows
for expr, result in rows:
    assert eval(expr) == result, (expr, eval(expr), result)
amount = 3520
assert f"{amount:*>12,.2f}" == "****3,520.00" and "`****3,520.00`" in md
assert f"{100000:,}" == "100,000" and "`f\"{100000:,}\"` gives `100,000`" in md
assert f"{2.678:.2f}" == "2.68" and f"{2.675:.2f}" == "2.67"
assert "Rs %.2f" % 541.5 == "Rs {:.2f}".format(541.5) == f"Rs {541.5:.2f}" == "Rs 541.50"
amount = 1250000
assert f"Rs {amount:,.2f}" == "Rs 1,250,000.00"
assert f"[{'Ram':>6}][{7:<3}]" == "[   Ram][7  ]" and "`[   Ram][7  ]`" in md
assert 150 * 10 == 1500 and 6 * 220 == 1320 and 20 * 35 == 700 and 18 + 4 + 8 == 30
assert 78 + 64.5 == 142.5 and 142.5 / 200 == 0.7125
# Q4
amount = 1234567.5
assert f"{amount:>15,.2f}" == "   1,234,567.50" and "`   1,234,567.50`" in md

# 1.6 operator table, check answers, Q7
assert (7 / 2, 7 // 2, 7 % 2, 2 ** 3) == (3.5, 3, 1, 8)
assert (10 == 10.0) is True and (not (5 > 3)) is False and 6 & 3 == 2
x = 5
x += 2
assert x == 7 and "a" in "Pokhara"
assert -7 == 2 * -4 + 1
assert 17 // 5 * 2 + 17 % 5 == 8 and 17 // 5 == 3 and 17 % 5 == 2
assert ("" or "Anonymous") == "Anonymous"
day = "Mon"
assert (day == "Sat" or "Sun") == "Sun" and (day in ("Sat", "Sun")) is False

# 1.7 try: halving.py is not followed by its output; the answer shows it
k = block_index("python", "# halving.py")
assert output_of(blocks[k][1]) == "4 0.625\n"
done.add(k)
k = block_index("text", "4 0.625")
done.add(k)
x, trace = 10, []
while x >= 1:
    x = x / 2
    trace.append(x)
assert trace == [5.0, 2.5, 1.25, 0.625]

# 1.8 error messages quoted in prose and answers
assert error_of("for i in range(3):\n    print(i)\n  print(i)\n").startswith(
    "IndentationError: unindent does not match any outer indentation level")
assert error_of("# result.py\nmarks = 72\nif marks >= 40:\nprint('Pass')\n").startswith(
    "IndentationError: expected an indented block after 'if' statement on line 3")
assert error_of("if True:\n        x = 1\n\ty = 2\n").startswith(
    "TabError: inconsistent use of tabs and spaces in indentation")
assert error_of("break").startswith("SyntaxError: 'break' outside loop")

# 1.9 courier answers and truth values
def courier(w):
    return 100 if w <= 1 else 100 + (w - 1) * 40 if w <= 5 else 260 + (w - 5) * 30
assert (courier(1), courier(5), courier(3.5), courier(8)) == (100, 260, 200, 350)
assert 100 + 4 * 40 == 260
assert all(not bool(v) for v in (False, 0, 0.0, "", [], (), {}, set(), None)) and bool("0")

# 1.10 fee growth arithmetic and check answer
assert round(80000 * 1.08 ** 3, 2) == 100776.96

# 1.11 report arithmetic
assert 78 + 64 + 85 + 59 == 286 and 286 / 4 == 71.5
assert len("momo") == 4 and list({"a": 1, "b": 2}) == ["a", "b"]
marks = [70, 80]
for m in marks:
    m = m + 5
assert marks == [70, 80]
assert len("Pokhara") == 7 and 1 < 5 < 10

# 1.12 range table (every row) and answers
rows = re.findall(r"^\| `(range\([^`]+\))` \| ([^|]+) \| (\d+) \|$", md, re.M)
assert len(rows) == 5, rows
for call, nums, count in rows:
    r = eval(call)
    shown = [] if "empty" in nums else [int(n) for n in nums.split()]
    assert list(r) == shown and len(r) == int(count), (call, list(r))
assert list(range(5, 51, 5)) == list(range(5, 55, 5)) == list(range(5, 55 + 1, 5))[:-1]
assert list(range(3, 30, 4)) == [3, 7, 11, 15, 19, 23, 27]
assert list(range(20, 5, -4)) == [20, 16, 12, 8]
assert error_of("range(0, 1, 0.1)") == "TypeError: 'float' object cannot be interpreted as an integer"
assert list(range(105, 201, 7))[-1] == 196 == 7 * 28 and 14 * (105 + 196) / 2 == 2107

# 1.13 check answer 1: correct PIN on the third try
k = block_index("python", "# atm_pin.py")
out, err, rc = run_script(blocks[k][1], "atm_pin.py", "1\n2\n4321\n")
assert out.count("Wrong PIN.") == 2 and out.endswith("PIN correct. Welcome!\n") and "blocked" not in out
assert 72 + 85 + 64 + 90 == 311 and 311 / 4 == 77.75

# Q14: the buggy mess bill and each of the errors the model answer names
k = block_index("python", "# mess_bill.py - buggy version")
buggy = blocks[k][1]
assert error_of(buggy).startswith("IndentationError: expected an indented block after 'if' statement on line 5")
done.add(k)
step1 = buggy.replace("\ndiscount = 0.1", "\n    discount = 0.1")
out, err, rc = run_script(step1, "q14a.py", "Ram\n28\n")
assert err.rstrip().splitlines()[-1] == "TypeError: '>' not supported between instances of 'str' and 'int'"
step2 = step1.replace('days = input("Days eaten: ")', 'days = int(input("Days eaten: "))')
out, err, rc = run_script(step2, "q14b.py", "Ram\n28\n")
assert err.rstrip().splitlines()[-1].startswith("TypeError: can only concatenate str (not \"builtin_function")
assert "28" * 150 == "28" * 150 and 28 * 150 == 4200 and round(4200 * 0.9, 2) == 3780.0
# Q13 claim: with wanted = 120 the loop else runs
k = block_index("python", "# find_roll.py")
assert output_of(blocks[k][1].replace("wanted = 112", "wanted = 120")) == "120 is absent\n"
# Q12: 227 / 300 as .2%
assert 78 + 64 + 85 == 227 and f"{227 / 300:.2%}" == "75.67%"

# ---------- 4. Nothing left unchecked ---------------------------------------
unchecked = [(k, l, b.splitlines()[0]) for k, (l, b) in enumerate(blocks)
             if l in ("python", "text") and k not in done]
assert not unchecked, f"code blocks not verified: {unchecked}"
assert md.count("[verify]") == 0

print(f"unit-01.verify.py ({sys.version.split()[0]}): all checks passed {checked}")
