"""Verify every code example, printed output and file content in Unit 3 (Python II) notes.

Code is read from unit-03.md itself, so the notes and this script cannot drift.
Blocks run in document order in ONE temporary folder, as for a student working
through the notes:

* "The file `X` contains:" + text block  -> X is written to the folder;
* "Now `X` contains:" + text block       -> the real X must match exactly;
* `>>>` sessions are replayed and compared (tracebacks: last line only);
* python blocks are run; the text block(s) right after them are the expected
  output. Scripts that call input() get STDIN below, echoed as a terminal does;
* every python/text block must be used by one of these rules.

The script then runs itself again with SIM_WINDOWS=1, which simulates Windows
text files as ../../python-I/units/unit-07.verify.py does: open() is
_pyio.open with os.linesep = "\\r\\n". Every printed output must be the same.

Run with any Python 3.10+; the notes show Python 3.12 output.
"""
import _pyio
import builtins
import code
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

SELF = Path(__file__).resolve()
md = (SELF.parent / "unit-03.md").read_text(encoding="utf-8")
FENCE = re.compile(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```[ \t]*\n", re.S | re.M)
blocks = [(m[1], textwrap.dedent(m[2]), m.start(), m.end()) for m in FENCE.finditer(md)]

WINDOWS = os.environ.get("SIM_WINDOWS") == "1"
NL = "\r\n" if WINDOWS else "\n"
_tmp = tempfile.TemporaryDirectory()
TMP = Path(_tmp.name).resolve()
os.chdir(TMP)
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
checked = {"repl": 0, "script": 0, "input_file": 0, "result_file": 0}

STDIN = {   # what the user types, one list per sample run
    "ask_marks.py": [["abc", "78"]],
    "roll_add_fixed.py": [["सीता", "85"], ["Ram", "abc"], ["Hari", "120"]],
}
SKIP = {"roll_add.py", "quiz.py"}      # question code: checked in section 2

RUNNER = TMP / "_runner.py"
RUNNER.write_text(textwrap.dedent('''
    import builtins, os, runpy, sys
    if os.environ.get("SIM_WINDOWS") == "1":
        import _pyio
        os.linesep = "\\r\\n"
        builtins.open = _pyio.open
    _input = builtins.input
    def echo_input(prompt=""):
        s = _input(prompt)
        print(s)
        return s
    builtins.input = echo_input
    runpy.run_path(sys.argv[1], run_name="__main__")
'''), encoding="utf-8")


@contextlib.contextmanager
def windows_files():
    saved = builtins.open, os.linesep
    if WINDOWS:
        builtins.open, os.linesep = _pyio.open, "\r\n"
    try:
        yield
    finally:
        builtins.open, os.linesep = saved


def run_script(src, name="check.py", typed=()):
    (TMP / name).write_text(src, encoding="utf-8")
    r = subprocess.run([sys.executable, str(RUNNER), name], input="".join(t + "\n" for t in typed),
                       capture_output=True, text=True, encoding="utf-8", cwd=TMP, env=ENV, timeout=20)
    return r.stdout, r.stderr, r.returncode


def output_of(src, typed=()):
    out, err, rc = run_script(src, typed=typed)
    assert rc == 0, err
    return out


def replay(session):
    console = code.InteractiveConsole({"__name__": "__main__"})
    lines, i = session.rstrip("\n").splitlines(), 0
    while i < len(lines):
        assert lines[i].startswith((">>>", "...")), f"unexpected line in session: {lines[i]!r}"
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out), windows_files():
            console.push(lines[i][4:])
        i += 1
        exp = []
        while i < len(lines) and not lines[i].startswith((">>>", "...")):
            exp.append(lines[i])
            i += 1
        exp, act = "\n".join(exp).rstrip(), out.getvalue().rstrip()
        if "Traceback" in exp:
            (b1, _, t1), (b2, _, t2) = exp.partition("Traceback"), act.partition("Traceback")
            exp, act = (b1, t1.splitlines()[-1]), (b2, t2.splitlines()[-1])
        assert exp == act, f"REPL mismatch:\n--- notes ---\n{exp}\n--- real ---\n{act}"


def traceback_lines(s):
    """Lines of a traceback. 3.13+ draws the ^ and ~ marks differently, so they
    are compared only on 3.12, the version the notes show."""
    lines = s.rstrip().splitlines()
    if sys.version_info[:2] != (3, 12):
        lines = [l for l in lines if set(l.strip()) - set("^~")]
    return lines


def compare_run(src, expected, name, typed=()):
    out, err, rc = run_script(src, name, typed)
    if WINDOWS:     # _pyio words this message differently from the real open()
        out = out.replace("can't write int to text stream", "write() argument must be str, not int")
    before, tb, trace = expected.partition("Traceback (most recent call last):\n")
    assert out == before, f"{name} output mismatch:\n--- notes ---\n{before}\n--- real ---\n{out}\n{err}"
    assert (rc != 0) == bool(tb), f"{name}: exit {rc}\n{err}"
    assert tb or not err, f"{name} printed a warning:\n{err}"
    if tb:
        # drop the runner's own frames: keep from the first frame of the script
        real = err[err.index(f'  File "{name}"'):] if f'  File "{name}"' in err else err
        assert traceback_lines(trace) == traceback_lines(real), f"{name} traceback:\n{err}"


# ---------- 1. Walk the blocks in document order -----------------------------
used = set()
for k, (lang, body, start, end) in enumerate(blocks):
    if k in used or lang == "mermaid":
        continue
    prev = md[blocks[k - 1][3] if k else 0:start].rstrip().splitlines()[-1:] or [""]
    if lang == "text":
        data = body.replace("\n", NL).encode("utf-8")
        if m := re.search(r"The file `([^`]+)` contains:$", prev[0]):
            (TMP / m[1]).write_bytes(data)
            checked["input_file"] += 1
        elif m := re.search(r"Now `([^`]+)` contains:$", prev[0]):
            assert (TMP / m[1]).read_bytes() == data, (m[1], (TMP / m[1]).read_bytes().decode())
            checked["result_file"] += 1
        else:
            raise AssertionError(f"text block not checked by any rule:\n{body}")
        continue
    assert lang == "python", lang
    if ">>> " in body:
        replay(body)
        checked["repl"] += 1
        continue
    m = re.match(r"# (\w+\.py)", body)
    name = m[1] if m else "snippet.py"
    if name in SKIP:
        continue
    assert ("input(" in body) == (name in STDIN), f"{name}: STDIN entry missing or not needed"
    for i, typed in enumerate(STDIN.get(name, [[]])):
        j = k + 1 + i
        expected = ""
        if blocks[j][0] == "text" and not md[blocks[j - 1][3]:blocks[j][2]].strip():
            expected = blocks[j][1]
            used.add(j)
        compare_run(body, expected, name, typed)
    checked["script"] += 1


# ---------- 2. Tables, prose and answers --------------------------------------
def need(text):
    assert text in md, f"not in notes: {text!r}"


def error_of(src):
    try:
        with windows_files():
            exec(compile(src, "<check>", "exec"), {})
    except Exception as e:  # noqa: BLE001
        return e
    raise AssertionError(f"expected an error from {src!r}")


def source(name):
    hits = [b for l, b, *_ in blocks if l == "python" and b.startswith(f"# {name} ")]
    assert len(hits) == 1, name
    return hits[0]


# 3.1 table: every example raises the exception named in its row
rows = re.findall(r"^\| (\w+Error) \| [^|]+ \| `([^`]+)` \|$", md, re.M)
assert len(rows) == 8, rows
for exc, src in rows:
    assert type(error_of(src)).__name__ == exc, (exc, src)
assert isinstance(error_of('print("Hi"'), SyntaxError)
assert isinstance(error_of('int("12.5")'), ValueError)
assert output_of('print((70 + 90) / 2)') == "80.0\n"

# 3.2 answers
src = source("share_bill.py")
out = output_of(src[:src.index("share(900")] + 'share(900, "-3")\n')
assert out == "Share among -3\n  try: finished\n  else: Rs -300.00 each\n  finally: always\n"
bad = source("ask_marks.py").replace("    else:\n", "    finally:\n")
out, err, rc = run_script(bad, typed=["abc"])
assert rc and "NameError" in err
assert isinstance(error_of("try:\n    x = 1\nelse:\n    y = 2\n"), SyntaxError)

# 3.3 tree (every arrow), answers, and the bracket rule
tree = re.search(r"Figure 3\.3.*?```", md, re.S)[0]
label = dict(re.findall(r"(\w)\[(\w+)\]", tree))
arrows = 0
for line in tree.splitlines():
    ids = re.findall(r"(?:^|--> ?)\s*(\w)(?:\[|\s|$)", line.strip())
    for p, c in zip(ids, ids[1:]):
        assert issubclass(getattr(builtins, label[c]), getattr(builtins, label[p])), (p, c)
        assert getattr(builtins, label[c]).__base__ is getattr(builtins, label[p]), (p, c)
        arrows += 1
assert arrows == 13, arrows
assert not issubclass(KeyboardInterrupt, Exception)
no_brackets = "try:\n    int('x')\nexcept ValueError, TypeError:\n    pass\n"
if sys.version_info >= (3, 14):
    compile(no_brackets, "<check>", "exec")
else:
    assert isinstance(error_of(no_brackets), SyntaxError)
assert isinstance(error_of(no_brackets.replace("TypeError:", "TypeError as e:")), SyntaxError)
src = source("canteen_order.py")
assert output_of(src[:src.index('order("momo"')] + 'order("pizza", "two")\n') == "Sorry, no pizza today\n"
assert output_of(source("quiz.py")) == "A\n"     # Q6

# 3.4 answers, and the guard in step 4
src = source("stock_sale.py")
silent = re.sub(r"super\(\).__init__\(f.*\)", "super().__init__()", src)
assert "Sorry, \nSold 3 samosa\n" in output_of(silent)
told = src.replace('print("Sorry,", e)', 'print("Sorry,", e, canteen.stock)')
assert "left {'samosa': 3}\n" in output_of(told)
unguarded = src.replace("if e.left > 0:", "if True:").replace("[7, 5, -2]", "[10, 5]")
out, err, rc = run_script(unguarded)
assert rc and err.rstrip().endswith("ValueError: quantity must be above 0")
assert "Sorry, only 0 samosa left\nStock:" in output_of(src.replace("[7, 5, -2]", "[10, 5]"))

# 3.5 the full mode table, row by row
probe = TMP / "probe.txt"
modes = re.findall(r"^\| `([rwax]\+?)` \| (yes|no) \| (yes|no) \| ([^|]+) \| ([^|]+) \| (start|end) \|$", md, re.M)
assert [m[0] for m in modes] == ["r", "w", "a", "x", "r+", "w+", "a+", "x+"]
for mode, rd, wr, exists, missing, pos in modes:
    for b in ("", "b"):
        enc = {} if b else {"encoding": "utf-8"}
        for there, told in ((True, exists), (False, missing)):
            probe.unlink(missing_ok=True)
            if there:
                probe.write_bytes(b"OLD")
            try:
                with open(probe, mode + b, **enc) as f:
                    assert (f.readable(), f.writable()) == (rd == "yes", wr == "yes"), mode
                    size = probe.stat().st_size
                    if size:
                        assert (f.tell() == size) == (pos == "end"), mode
                result = "creates it" if not there else "truncates it" if not size else "keeps it"
            except OSError as e:
                result = type(e).__name__
            assert result == told.replace("opens it", "keeps it"), (mode, there, result)
assert type(error_of('open("win.txt", "rb", encoding="utf-8")')) is ValueError
e = error_of('with open("draft.txt", "w", encoding="utf-8") as f:\n    f.read()')
assert isinstance(e, io.UnsupportedOperation) and (WINDOWS or str(e) == "not readable")   # _pyio words it differently
assert len("नेपाल") == 5 and all(len(c.encode("utf-8")) == 3 for c in "नेपाल")
assert type(error_of('"नेपाल".encode("cp1252")')) is UnicodeEncodeError
assert type(error_of('"विद्या".encode("utf-8").decode("cp1252")')) is UnicodeDecodeError
default = subprocess.run([sys.executable, "-c", "import sys; print(sys.flags.utf8_mode)"], capture_output=True,
                         text=True, env={"PATH": "", "LC_ALL": "C.UTF-8"}).stdout.strip()
assert default == ("1" if sys.version_info >= (3, 15) else "0"), default       # UTF-8 default from 3.15
with windows_files():                                                          # \n is stored as \r\n on Windows
    with open("nl.txt", "w", encoding="utf-8") as f:
        f.write("a\n")
assert Path("nl.txt").read_bytes() == b"a" + NL.encode()

# 3.6 answer 1: sales_report.py with the whole loop, including total += amount, in one try
old = source("sales_report.py")
loop = old[old.index("    for number"):old.index("        try:\n")]
whole = (old[:old.index("    for number")] + "    try:\n" + textwrap.indent(loop, "    ")
         + '            item, amount = line.split(",")\n            amount = int(amount)\n'
         + "            total += amount\n"
         + '    except ValueError:\n        print(f"Line {number} skipped: {line}")\n'
         + old[old.index('print("Total'):])
assert output_of(whole) == "Line 2 skipped: tea,absent\nTotal: Rs 1800\n"
need("1. `Line 2 skipped: tea,absent`, then `Total: Rs 1800`.")

# 3.7 answers: adding again after the update; second run of log_visit.py; unknown name
out, err, rc = run_script(source("dues_pay.py").replace('dues["Ram"]', 'dues["Bina"]'))
assert "KeyError" in err and "Ram,300" in Path("dues.txt").read_text(encoding="utf-8")
output_of(source("dues_add.py"))
assert Path("dues.txt").read_text(encoding="utf-8").split() == [
    "सीता,1500", "Ram,300", "Hari,2200", "सीता,1500", "Ram,800", "Hari,2200"]
assert output_of(source("log_visit.py")) == "Lines: 4\n"
with open("two.txt", "w", encoding="utf-8") as f:
    f.writelines(["a\n", "b\n"])
assert Path("two.txt").read_text(encoding="utf-8") == "a\nb\n"

# 3.8 table parents; a folder; clause order
for child, parent in re.findall(r"^\| (\w+Error) \| [^|]+ \| (OSError|ValueError)(?: \(through UnicodeError\))? \|$", md, re.M):
    assert issubclass(getattr(builtins, child), getattr(builtins, parent)), child
assert not issubclass(UnicodeDecodeError, OSError)
assert isinstance(error_of('open(".", encoding="utf-8")'), (IsADirectoryError, PermissionError))
src = source("load_marks.py")
assert ".: cannot open, " in output_of(src[:src.index("for name in")] + 'load_marks(".")\n')

# 3.9 answer 3
assert type(error_of('with open("none.txt") as f:\n    pass')) is FileNotFoundError

# 3.9: an __exit__ that returns True stops the exception
src = source("lab_door.py")
assert "Handled outside" not in output_of(src.replace('error:", exc)', 'error:", exc)\n        return True'))

# Q7 "0" case
src = source("fare.py")
out, err, rc = run_script(src[:src.index('fare(600, "3")')] + 'fare(600, "0")\n')
assert out == "Done\n" and "ZeroDivisionError" in err

# Q13: the buggy program prints File error for good and for bad marks, and loses the file
buggy = source("roll_add.py")
for marks in ("85", "abc"):
    Path("class_marks.txt").write_text("old\n", encoding="utf-8")
    assert output_of(buggy, ["Sita", marks]).endswith("File error\n")
    assert Path("class_marks.txt").read_text(encoding="utf-8") == ""
assert type(error_of('"Sita" + "," + int("85")')) is TypeError

assert "[verify]" not in md
print(f"unit-03.verify.py ({sys.version.split()[0]}, {'simulated Windows' if WINDOWS else 'normal'}): "
      f"all checks passed {checked}")
if not WINDOWS:
    sys.stdout.flush()
    sys.exit(subprocess.run([sys.executable, str(SELF)],
                            env=dict(os.environ, SIM_WINDOWS="1")).returncode)
