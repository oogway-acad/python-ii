"""Verify every code example and printed output in Unit 8 (Python II) notes.

Code is read from unit-08.md itself, so the notes and this script cannot drift:

* every `>>>` session is replayed (sessions of one topic share one console, as
  a student would type them) and compared with the notes;
* every script (`# name.py` first line) followed by a `text` block is run and
  its output compared exactly;
* section 3 checks prose, tables and answers;
* section 4 builds the Django site of topic 8.11 from the notes, with the
  commands of the notes, in a temp folder, starts runserver on a free port and
  opens the pages. It needs ../.venv (Django) and is skipped with a message if
  that is missing;
* every python/text/bat block must be checked, or the script fails.

Run with any Python 3.10+; the notes show Python 3.12 output.
"""
import code
import contextlib
import io
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-08.md").read_text(encoding="utf-8")
found = list(re.finditer(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M))
blocks = [(m.group(1), textwrap.dedent(m.group(2))) for m in found]
# the heading above each block: sessions under one heading share a console
heads = [re.findall(r"^(?:## .*|### \d.*|\*\*Q\d+\.)", md[:m.start()], re.M)[-1] for m in found]
TMP = Path(tempfile.mkdtemp())
done = set()
checked = {"repl": 0, "script": 0, "sample_run": 0}
STDIN = {}          # no example in this unit uses input()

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
consoles = {}


def replay(session, head):
    console = consoles.setdefault(head, code.InteractiveConsole({"__name__": "__main__"}))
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
        for exp, act in replay(body, heads[k]):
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


def src(name):
    return blocks[block_index("python", f"# {name} ")][1]


def output_of(text):
    out, err, rc = run_script(text, "check.py")
    assert rc == 0, err
    return out


def error_of(f):
    try:
        f()
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"
    raise AssertionError("expected an error")


def full(p, *texts):
    return [bool(re.fullmatch(p, t)) for t in texts]


# Before you start, 8.1
assert "a, b;c".split(", ") == ["a", "b;c"] and (len("\n"), len(r"\n")) == (1, 2)
assert re.split(r"[, ]", "a, b") == ["a", "", "b"]
assert re.split(r"\s+", "a  b c") == ["a", "b", "c"] and re.split(r",", ",tea") == ["", "tea"]
assert len("\b") == 1

# 8.2: special characters, answers, what strptime alone accepts
assert full(r"Rs. 50", "Rs. 50", "Rsx 50", "Rs 50") == [True, True, False]
assert full(r"\d\d\.\d\d", "35.00", "35x00") == [True, False]
assert datetime.strptime("2026-2-3", "%Y-%m-%d").day == 3
assert full(r"[\w.+-]+@[\w.-]+\.\w+", "nobody@nowhere.np") == [True]
assert re.fullmatch(r".", "\n") is None

# 8.3: the quantifier table, checks
for p, good, bad in [(r"plates?", ["plate", "plates"], "platess"), (r"\d*", ["", "7", "700"], "7a"),
                     (r"\d+", ["7", "700"], ""), (r"\d{4}", ["2026"], "202"),
                     (r"\d{1,2}", ["5", "15"], "155"), (r"\d{3,}", ["977", "9770"], "97")]:
    assert all(full(p, *good)) and full(p, bad) == [False] and f"`{p}`" in md, p
assert full(r"\d{1, 2}", "5", "15") == [False, False]
assert "nothing to repeat at position 0" in error_of(lambda: re.compile("*a"))
assert full(r"ha+", "haaa", "haha") == [True, False] and full(r"(ha)+", "haha") == [True]
assert full(r"\d{2,3}", "7", "77", "777", "7777") == [False, True, True, False]
assert re.findall(r"<.+>", "<b>hi</b>") == ["<b>hi</b>"]
assert re.findall(r"<.+?>", "<b>hi</b>") == re.findall(r"<[^>]+>", "<b>hi</b>") == ["<b>", "</b>"]

# 8.4
assert error_of(lambda: re.match("x", "a").group()) == "AttributeError: 'NoneType' object has no attribute 'group'"
assert re.findall("x", "a") == [] and 78 + 85 + 91 == 254
assert re.findall(r"\d", "Room 12") == ["1", "2"] and re.findall(r"\d+", "Room 12") == ["12"]
assert re.match(r"tea", "tea and momo") and re.match(r"momo", "tea and momo") is None
assert len(re.findall(r"(\d+)-(\d+)-(\d+)", "2026-12-15")[0]) == 3

# 8.5: classes, Nepali text, answers
assert re.findall(r"\btea\b", "teacher tea") == ["tea"]
assert full(r"\d{4}", "२०८३") == [True] and full(r"[0-9]{4}", "२०८३") == [False]
assert len(re.findall(r"\w+", "नेपाल")) > 1 and re.findall("[ऀ-ॿ]+", "नेपाल") == ["नेपाल"]
assert re.findall(r"[ऀ-ॿ]+", "नेपाल") == ["नेपाल"] and not re.match(r"\w", "े")
assert full(r"[.+]", ".", "+", "a") == [True, True, False] and len("\1") == 1
assert re.sub(r"[^0-9]", "", "984-100 0002") == re.sub(r"\D", "", "984-100 0002") == "9841000002"
assert re.sub(r"tea", "coffee", "teacher") == "coffeecher"

assert "+9779841000002" in output_of(src("notice.py").replace("9841000002", "+9779841000002"))
assert re.findall("[\u0900-\u097F]+", "काठमाडौँ।") == ["काठमाडौँ।"]
assert re.search(r"^\d+$", "12\n") and not re.fullmatch(r"\d+", "12\n")

# 8.6
assert re.search(r"\d{10}", "abc98410000021234") and re.search(r"\d+", "Room 12, floor 3").group() == "12"
assert hasattr(re, "prefixmatch") == (sys.version_info >= (3, 15))
assert hasattr(re.compile("a"), "search")
# amounts with commas must not be cut at the comma
pay = src("payments.py")
for old, new in [("Rs 4500", "Rs 4,500"), ("Rs.12,000", "Rs. 12,000")]:
    assert old in pay
    pay = pay.replace(old, new)
assert "2026-12-10 4500\n2026-12-11 12000\n" in output_of(pay) and "Total: Rs 16500" in output_of(pay)
assert "Total: Rs 4950" in output_of(src("payments.py").replace("Rs.12,000", "Rs 450.50"))
report = src("message_report.py").replace("Rs 3000", "Rs 12,000")
assert "Rs 4,500" in report and "Total: Rs 16500" in output_of(report)

# 8.7: prose and answers
bad = src("bill_thread.py").replace("super().__init__()", "pass")
assert run_script(bad)[1].rstrip().endswith("RuntimeError: thread.__init__() not called")
assert output_of(src("kitchen.py").replace("t.join()\n", "")) == \
    "Main: taking the next order\nMain: serving\nReady: momo\n"

# 8.8: start+join in one loop loses the benefit; CPU work gains nothing with the GIL
one_loop = src("notices.py").replace("    t.start()\nfor t in threads:\n", "    t.start()\n")
assert output_of(one_loop).rstrip().endswith("6 seconds")


def count_down():
    n = 3_000_000
    while n:
        n -= 1


def ratio():
    t0 = time.perf_counter()
    count_down(), count_down()
    t1 = time.perf_counter()
    ts = [threading.Thread(target=count_down) for _ in range(2)]
    [t.start() for t in ts], [t.join() for t in ts]
    return (time.perf_counter() - t1) / (t1 - t0)


if getattr(sys, "_is_gil_enabled", lambda: True)():
    assert max(ratio() for _ in range(3)) > 0.7       # two real cores would give about 0.5

# root.after() and a thread keep a window alive (prose in 8.8); needs a display
AFTER = """
import threading, time, tkinter as tk
try:
    root = tk.Tk()
except tk.TclError:
    print("ok")
    raise SystemExit
root.withdraw()
label = tk.Label(root, text="wait")
ticks = []
t = threading.Thread(target=time.sleep, args=(0.5,))
def check():
    ticks.append(1)
    if t.is_alive():
        root.after(100, check)
    else:
        label.config(text="done")
        root.quit()
t.start()
root.after(100, check)
root.mainloop()
assert label["text"] == "done" and len(ticks) > 2
print("ok")
"""
assert output_of(AFTER) == "ok\n"

# 8.9: lock inside the function (check 2); the unlocked last seat (try)
inner = src("fund_lock.py").replace("\nlock = threading.Lock()", "").replace(
    "    global balance\n", "    global balance\n    lock = threading.Lock()\n")
assert output_of(inner) == "Balance: Rs 700\n"
no_lock = src("last_seat.py").replace("with lock:", "if True:")
assert output_of(no_lock) == "Booked\nBooked\nSeats left: -1\n"
released = threading.Lock()
with contextlib.suppress(ValueError):
    with released:
        raise ValueError
assert not released.locked()

# 8.10: try, exception in one thread, daemon threads
tried = src("life_cycle.py").replace("t.join()\n", 't.join(timeout=0.1)\nprint("Waited:", t.is_alive())\nt.join()\n')
assert "Waited: True\nTerminated: False" in output_of(tried)
out, err, rc = run_script("""import threading, time
def bad(): raise ValueError("x")
def good(): time.sleep(0.2); print("good")
ts = [threading.Thread(target=f) for f in (bad, good, good)]
[t.start() for t in ts]; [t.join() for t in ts]
print("main", ts[0].is_alive(), ts[0].join(timeout=2))
""")
assert out.count("good") == 2 and out.endswith("main False None\n") and "ValueError: x" in err and rc == 0
t0 = time.perf_counter()
assert output_of("import threading, time\nthreading.Thread(target=time.sleep, args=(20,), daemon=True).start()\n") == ""
assert time.perf_counter() - t0 < 10

# Practice
assert re.findall(r"(\w+)=(\d+)", "a=5, b=12") == [("a", "5"), ("b", "12")]
assert re.split(r"[=,]\s*", "a=5, b=12") == ["a", "5", "b", "12"]
assert re.sub(r"\d+", "#", "Room 12, floor 3") == "Room #, floor #"
assert re.search(r"\d+", "Room 12").group() == "12" and re.match(r"\d+", "Room 12") is None
k = block_index("python", "# forms_buggy.py")
assert output_of(blocks[k][1]) == "Form 1\nForm 1\n"
done.add(k)


# ---------- 4. Django (topic 8.11) ------------------------------------------
create = block_index("bat", "mkdir web")
run_cmd = block_index("bat", "python manage.py runserver")
tree = block_index("text", "college/ ")
page = block_index("text", "Canteen\n")
view_k = block_index("python", "# canteen/views.py")
urls_k = block_index("python", "# college/urls.py")
hours_k = block_index("python", "def hours(request):")
path_k = block_index("python", 'path("hours/"')
done |= {create, run_cmd, tree, page, view_k, urls_k, hours_k, path_k}

BIN = HERE.parent / ".venv" / ("Scripts" if os.name == "nt" else "bin")
VPY = BIN / ("python.exe" if os.name == "nt" else "python")
if not VPY.exists():
    django_note = f"Django part SKIPPED: {VPY} not found (py -m venv .venv, then pip install django)"
else:
    version = subprocess.run([VPY, "-m", "django", "--version"], capture_output=True, text=True)
    assert version.returncode == 0, f".venv exists but has no Django: {version.stderr}"
    assert f"Django {version.stdout.strip()} " in md, "Django version in the notes is out of date"
    cwd = TMP
    # the .venv of the course replaces these three lines
    ready = ["py -m venv .venv", r".venv\Scripts\activate", "python -m pip install django"]
    for line in blocks[create][1].splitlines():
        cmd, *args = line.split()
        if line in ready:
            ready.remove(line)
        elif cmd == "mkdir":
            (cwd / args[0]).mkdir()
        elif cmd == "cd":
            cwd = cwd / args[0]
        elif cmd == "django-admin":
            subprocess.run([VPY, "-m", "django", *args], cwd=cwd, check=True)
        else:
            assert cmd == "python", line
            subprocess.run([VPY, *args], cwd=cwd, check=True)
    assert ready == []
    for f in ["manage.py", "college/settings.py", "college/urls.py", "canteen/views.py", "canteen/models.py"]:
        assert (cwd / f).is_file() and Path(f).name in blocks[tree][1], f
    assert "INSTALLED_APPS" in (cwd / "college/settings.py").read_text()

    def get(path):
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=10) as r:
            return r.read().decode()

    def serve(view, urls):
        """Write the two files, start the server, return it when it answers."""
        global port
        (cwd / "canteen/views.py").write_text(view, encoding="utf-8")
        (cwd / "college/urls.py").write_text(urls, encoding="utf-8")
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        p = subprocess.Popen([VPY, *blocks[run_cmd][1].split()[1:], str(port), "--noreload"], cwd=cwd,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            with contextlib.suppress(OSError), socket.create_connection(("127.0.0.1", port), 1):
                return p
            assert p.poll() is None, "runserver stopped"
            time.sleep(0.1)
        p.kill()
        raise AssertionError("runserver did not answer")

    view, urls = blocks[view_k][1], blocks[urls_k][1]
    server = serve(view, urls)
    try:
        html = get("/menu/")
        assert re.sub(r"(<[^>]+>)+", "\n", html).strip() == blocks[page][1].strip(), html
        try:
            get("/")
            raise AssertionError("/ should give 404")
        except urllib.error.HTTPError as e:
            assert e.code == 404
            e.close()
    finally:
        server.kill()
        server.wait()
    # the try: one more view (sleeping 1 s, to test "each request in its own thread")
    slow = "\nimport time\ndef slow(request):\n    time.sleep(1)\n    return HttpResponse('slow')\n"
    server = serve(view + "\n" + blocks[hours_k][1] + slow,
                   urls.replace("]\n", "    " + blocks[path_k][1] + '    path("slow/", views.slow),\n]\n'))
    try:
        assert get("/hours/") == "Open 7 am to 6 pm" and "Veg momo" in get("/menu/")
        t = threading.Thread(target=get, args=("/slow/",))
        t.start()
        time.sleep(0.2)
        get("/hours/")
        assert t.is_alive(), "a slow page should not stop the others"
        t.join()
    finally:
        server.kill()
        server.wait()
    django_note = f"Django {version.stdout.strip()} site built, served and opened"


# ---------- 5. Nothing unchecked --------------------------------------------
left = [b[:60] for k, (lang, b) in enumerate(blocks) if lang != "mermaid" and k not in done]
assert not left, f"unchecked blocks: {left}"
shutil.rmtree(TMP, ignore_errors=True)
print(f"unit 8 OK on Python {sys.version.split()[0]}: {checked['repl']} sessions, "
      f"{checked['script']} scripts; {django_note}")
