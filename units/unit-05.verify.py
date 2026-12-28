"""Verify every code example, window sketch and printed output in Unit 5 (Tkinter).

Code is read from unit-05.md itself, so the notes and this script cannot drift.

* `>>>` sessions are replayed and compared with the notes;
* every script runs in its own process with real widgets. The root window is
  withdrawn as soon as it is made, so nothing appears on the desktop, and
  mainloop() is replaced by the script's entry in DRIVERS: that code plays the
  user (types, presses, ticks), then the window is destroyed;
* snap() in a driver records the text of every placed widget at that moment.
  The n-th snap must match the n-th sketch (a text block starting with "+-");
  the other text block after a script is its exact console output.

Any error inside a Tkinter handler fails the run, unless a driver expects it.
Needs a display. Run with Python 3.10+; the notes show Python 3.12 / Tk 8.6.
"""
import code
import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import textwrap
import tkinter as tk
from pathlib import Path

HERE = Path(__file__).parent
md = (HERE / "unit-05.md").read_text(encoding="utf-8")
blocks = [(lang, textwrap.dedent(body)) for lang, body in
          re.findall(r"^[ \t]*```(\w*)\n(.*?)^[ \t]*```", md, re.S | re.M)]
TMPDIR = tempfile.TemporaryDirectory()
TMP = Path(TMPDIR.name)
done = set()
checked = {"repl": 0, "script": 0, "sketch": 0}

# ---------- The user's actions for each script (runs inside mainloop()) ------
DRIVERS = {
    "events.py": """
        click(label, 12, 5); button.invoke(); snap()
        add_0 = errors_of(lambda: (label.bind("<Button-1>", add), click(label)))
        assert add_0 == ["TypeError: add() takes 0 positional arguments but 1 was given"], add_0
    """,
    "namaste.py": "snap(); button.invoke(); snap()",
    "layout.py": """
        snap()
        assert [w.winfo_manager() for w in (form, bar)] == ["pack", "pack"]
        assert {w.winfo_manager() for w in form.winfo_children()} == {"grid"} and len(form.winfo_children()) == 4
        assert {w.winfo_manager() for w in bar.winfo_children()} == {"pack"} and len(bar.winfo_children()) == 2
        find("Close").invoke(); closed()
    """,
    "counter.py": """
        assert app.minus["state"] == "disabled"
        app.minus.invoke(); assert app.count == 0      # disabled: ignores the press
        app.plus.invoke(); app.plus.invoke(); snap()
        assert app.minus["state"] == "normal"
        app.minus.invoke(); assert app.minus["state"] == "normal"
        app.minus.invoke(); assert app.minus["state"] == "disabled" and app.count == 0
    """,
    "command_trap.py": "bad.invoke(); good.invoke()",
    "plates.py": """
        for typed, message in table:
            put(entry, "" if typed == "(empty)" else typed)
            find("Show cost").invoke(); assert result["text"] == message, (typed, result["text"])
            result.config(text=""); press_return(entry); assert result["text"] == message
        put(entry, "12"); press_return(entry); snap()
        put(entry, "-4"); show_cost(); assert result["text"] == "Order at least 1 plate"
        def no_try(): int(entry.get())                  # the claim about a forgotten try
        b = tk.Button(root, command=no_try); put(entry, "three")
        assert errors_of(b.invoke) == ["ValueError: invalid literal for int() with base 10: 'three'"]
        assert root.winfo_exists()
        entry.delete(0, "end"); entry.insert(0, "1"); assert entry.get() == "1"
    """,
    "feedback.py": """
        box.insert("1.0", "Dear sir,\\nMomo is cold.")
        find("Count").invoke(); snap()
        find("Clear").invoke(); assert box.get("1.0", "end-1c") == "" and status["text"] == "Words: 0"
        assert len(box.get("1.0", "end")) == 1
    """,
    "extras.py": """
        s, b = find("Student (10% off)"), find("Take-away box (Rs 20)")
        seen = {(False, 0): label["text"]}
        for w in (s, b, s, b, b, s):
            w.invoke(); seen[(student.get(), box.get())] = label["text"]
        assert seen == {(False, 0): "Pay: Rs 300.00", (True, 0): "Pay: Rs 270.00",
                        (False, 1): "Pay: Rs 320.00", (True, 1): "Pay: Rs 290.00"}, seen
        snap()
    """,
    "canteen_app.py": """
        def order(*qty):
            for e, q in zip(app.entries.values(), qty): put(e, q)
            find("Total").invoke()
        find("Student (10% off)").invoke()
        order("2", "1", "3"); snap()
        order("2", "one", "3")
        assert app.status["text"] == "Chowmein: type a whole number" and shown(app.bill) == ""
        order("2", "1", "-3"); assert app.status["text"] == "Milk tea: cannot be negative"
        order("", "1", "3"); assert app.status["text"] == "Veg momo: type a whole number"
        order("2", "1", "3"); app.bill.insert("1.0", "x"); assert "x" not in shown(app.bill)
        find("Clear").invoke()
        assert [e.get() for e in app.entries.values()] == ["0"] * 3 and not app.student.get()
        assert shown(app.bill) == "" == app.status["text"]
        find("Total").invoke(); assert shown(app.bill).split() == ["Total", "Rs", "0.00"]
        assert make_bill({"Veg momo": 2}, False).split()[-1] == "300.00"
        assert "Discount" not in make_bill({"Veg momo": 0}, True) and "-0.00" not in make_bill({"Veg momo": 0}, True)
        find("Student (10% off)").invoke(); find("Total").invoke()
        assert shown(app.bill).split() == ["Total", "Rs", "0.00"]
        MENU["Thukpa"] = 200; extra = CanteenApp(tk.Frame(root)); assert list(extra.entries)[-1] == "Thukpa"
    """,
    # answers
    "events2.py": "click(label); button.invoke()",
    "namaste2.py": """
        find("Say namaste").invoke(); assert message["text"] == "Namaste, class!"
        find("Reset").invoke(); snap()
    """,
    "login.py": "snap(); assert find('Login').grid_info()['columnspan'] == 2",
    "counter2.py": """
        find("-1").invoke(); assert app.count == 0
        for t in ("+5", "+1", "-1"): find(t).invoke()
        snap()
    """,
    "average.py": """
        put(python_box, "x"); put(maths_box, "65"); average(); assert result["text"] == "Type numbers only"
        put(python_box, "78"); find("Average").invoke(); snap()
    """,
    "sign.py": "box.insert('1.0', 'Momo is cold.'); find('Sign').invoke(); snap()",
    "password.py": """
        put(entry, "momo123"); assert entry["show"] == "*"
        find("Show password").invoke(); assert entry["show"] == ""; snap()
        find("Show password").invoke(); assert entry["show"] == "*"
    """,
    "celsius.py": """
        put(entry, "hot"); find("Convert").invoke(); assert result["text"] == "Type a number, like 25"
        put(entry, "25"); find("Convert").invoke(); snap()
    """,
    "intro.py": """
        find("Build").invoke(); assert shown(output) == "Please type your name."
        put(name_box, "Sita Sharma"); find("Hostel student").invoke()
        find("Build").invoke(); find("Build").invoke(); snap()
    """,
    "mess_app.py": """
        for typed, msg in (("x", "Type a whole number"), ("2.5", "Type a whole number"), ("", "Type a whole number"),
                           ("0", "Days must be 1 to 31"), ("-3", "Days must be 1 to 31"), ("40", "Days must be 1 to 31"),
                           ("28", "Bill: Rs 4,200.00")):
            put(app.days, typed); find("Show bill").invoke(); assert app.result["text"] == msg
        find("Vegetarian").invoke(); press_return(app.days); snap()
        assert mess_bill(28, True) == 3640
    """,
    "tea_fixed.py": """
        for typed, msg in (("three", "Type a whole number"), ("", "Type a whole number"), ("0", "At least 1 cup")):
            put(entry, typed); find("Total").invoke(); assert result["text"] == msg
        put(entry, "3"); find("Total").invoke(); snap()
    """,
}

RUNNER = TMP / "_runner.py"
RUNNER.write_text(r'''
import json, sys, textwrap, tkinter as tk, traceback
script, driver, table, snapfile = sys.argv[1:5]
table, snaps, errors, loops = json.loads(table), [], [], []
real_init = tk.Tk.__init__
def init(self, *a, **k):
    real_init(self, *a, **k)
    self.withdraw()                        # never shown: no event is processed before this
tk.Tk.__init__ = init
tk.Tk.report_callback_exception = lambda self, t, v, tb: errors.append(f"{t.__name__}: {v}")

def everything(w):
    for c in w.winfo_children():
        yield c
        yield from everything(c)
def shown(box):
    return box.get("1.0", "end-1c")

def mainloop(root, n=0):
    loops.append(1)
    def snap():
        root.update()
        out = []
        for w in everything(root):
            assert w.winfo_manager(), f"{w} was never placed"
            kind = w.winfo_class()
            if kind in ("Label", "Button"):
                out.append([kind, w["text"]])
            elif kind == "Checkbutton":
                on = str(w.getvar(str(w["variable"]))) in ("1", "True")
                out.append([kind, ("[x] " if on else "[ ] ") + w["text"]])
            elif kind == "Entry":
                out.append([kind, w.get()])
            elif kind == "Text":
                out += [[kind, line.ljust(w["width"])] for line in shown(w).split("\n")]
        # texts of widgets that plain pack() centres in the window
        centred = [w["text"] for w in root.winfo_children() if w.winfo_class() in ("Label", "Button", "Checkbutton")
                   and w["text"] and w.winfo_manager() == "pack" and w.pack_info()["side"] == "top"
                   and w.pack_info()["anchor"] == "center"]
        snaps.append([root.title(), out, centred])
    def find(text):
        hits = [w for w in everything(root) if w.winfo_class() in ("Button", "Checkbutton") and w["text"] == text]
        assert len(hits) == 1, (text, hits)
        return hits[0]
    def put(entry, text):
        entry.delete(0, "end"); entry.insert(0, text)
    def click(w, x=1, y=1):
        w.winfo_id()                       # creates the hidden X window, so events reach it
        w.event_generate("<Button-1>", x=x, y=y)
        w.event_generate("<ButtonRelease-1>", x=x, y=y)
    def press_return(w):
        # A hidden window cannot have the keyboard focus, so the script bound to
        # <Return> is also bound to a virtual event, which needs no focus.
        w.winfo_id()
        bound = w.tk.call("bind", w._w, "<Return>")
        assert bound, "nothing bound to <Return>"
        w.tk.call("bind", w._w, "<<VerifyReturn>>", bound)
        w.event_generate("<<VerifyReturn>>")
    def errors_of(action):
        action(); got = errors[:]; errors.clear()
        return got
    def closed():
        try: root.winfo_exists()
        except tk.TclError: return
        raise AssertionError("window still open")
    ns.update(snap=snap, find=find, put=put, click=click, press_return=press_return, errors_of=errors_of,
              closed=closed, shown=shown, table=table, everything=everything)
    exec(textwrap.dedent(driver), ns)
    try:
        assert root.state() == "withdrawn"
        root.destroy()                     # the user closes the window
    except tk.TclError:
        pass
tk.Misc.mainloop = mainloop

ns = {"__name__": "__main__"}
exec(compile(open(script, encoding="utf-8").read(), script, "exec"), ns)
assert not errors, errors
json.dump([snaps, len(loops)], open(snapfile, "w"))
''', encoding="utf-8")


def run(src, name, driver, table=()):
    f, snapfile = TMP / name, TMP / "snaps.json"
    f.write_text(src, encoding="utf-8")
    snapfile.unlink(missing_ok=True)
    r = subprocess.run([sys.executable, str(RUNNER), str(f), driver, json.dumps(list(table)), str(snapfile)],
                       capture_output=True, text=True, cwd=TMP, timeout=30)
    snaps, loops = json.loads(snapfile.read_text()) if snapfile.exists() else ([], 0)
    return r, snaps, loops


def check_sketch(sketch, snap, name):
    """Every widget's text is in the sketch, in order for each kind, and nothing else is."""
    title, widgets, centred = snap
    lines = sketch.rstrip("\n").splitlines()
    assert len({len(l) for l in lines}) == 1, f"{name}: sketch lines have different lengths"
    assert lines[0].startswith(f"+- {title} -"), f"{name}: title {title!r} not in sketch"
    body = "\n".join(l[1:-1] for l in lines[1:-1])
    for text in centred:
        row = next(l for l in body.split("\n") if text in l)
        left, right = len(row) - len(row.lstrip()), len(row) - len(row.rstrip())
        assert abs(left - right) <= 1, f"{name}: {text!r} should be centred\n{sketch}"
    for kind, text in widgets:
        if kind == "Button":
            pat = r"\[ +" + re.escape(text) + r" +\]"
        elif kind == "Entry":
            pat = r"\|" + re.escape(text) + r"_+\|"
        elif kind == "Text":
            pat = r"\|" + re.escape(text) + r"\|"          # padded to the real width
        else:
            pat = re.escape(text)
        assert re.search(pat, body), f"{name}: {kind} {text!r} is not in the sketch\n{sketch}"
        body = re.sub(pat, "", body, count=1)
    assert not re.sub(r"[\s|]", "", body), f"{name}: sketch shows something the window does not: {body!r}"


# ---------- 1. Scripts, sketches and console output --------------------------
plates_rows = re.findall(r"^\| `?([^`|]+?)`? \| ((?:Cost|Type|Order)[^|]+?) \|$", md, re.M)
assert len(plates_rows) == 5, plates_rows
used = set()
for k, (lang, body) in enumerate(blocks):
    m = re.match(r"# (\w+\.py)", body)
    if lang != "python" or not m or m.group(1) == "tea_buggy.py":
        continue
    name = m.group(1)
    assert name[:-3] not in sys.stdlib_module_names, f"{name} hides a standard module"
    follow = []
    j = k + 1
    while j < len(blocks) and blocks[j][0] in ("text", "mermaid"):
        if blocks[j][0] == "text":
            follow.append(j)
        j += 1
    sketches = [j for j in follow if blocks[j][1].startswith("+-")]
    outputs = [j for j in follow if j not in sketches]
    gui = "tkinter" in body
    assert gui == (name in DRIVERS), f"{name}: driver missing or not needed"
    r, snaps, loops = run(body, name, DRIVERS.get(name, ""), plates_rows)
    assert r.returncode == 0 and not r.stderr, f"{name} failed:\n{r.stderr}"
    assert loops == (1 if gui else 0), f"{name}: mainloop() called {loops} times"
    assert len(snaps) == len(sketches), f"{name}: {len(sketches)} sketches, {len(snaps)} snaps"
    for j, snap in zip(sketches, snaps):
        check_sketch(blocks[j][1], snap, name)
        checked["sketch"] += 1
    expected = "".join(blocks[j][1] for j in outputs)
    assert r.stdout == expected, f"{name}:\n--- notes ---\n{expected}\n--- real ---\n{r.stdout}"
    done.update(follow, [k])
    used.add(name)
    checked["script"] += 1
assert used >= set(DRIVERS), set(DRIVERS) - used

# ---------- 2. Replay every >>> session (hidden windows) ---------------------
real_init = tk.Tk.__init__


def hidden_init(self, *a, **k):
    real_init(self, *a, **k)
    self.withdraw()


tk.Tk.__init__ = hidden_init
MIX_86 = "cannot use geometry manager grid inside . which already has slaves managed by pack"
MIX_90 = "pack is already managing its content windows"
assert MIX_86 in md and MIX_90 in md


def replay(session):
    ns = {"__name__": "__main__"}
    console = code.InteractiveConsole(ns)
    lines, i = session.rstrip("\n").splitlines(), 0
    while i < len(lines):
        assert lines[i].startswith((">>>", "...")), lines[i]
        src, out = lines[i], io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            console.push(src[4:])
        i += 1
        exp = []
        while i < len(lines) and not lines[i].startswith((">>>", "...")):
            exp.append(lines[i])
            i += 1
        act = out.getvalue().rstrip().splitlines()
        if exp and exp[0].startswith("Traceback"):
            exp, act = exp[-1:], act[-1:]
            if MIX_86 in exp[0] and tk.TkVersion >= 9:
                assert MIX_90 in act[0] and "TclError" in act[0], act
                continue
        assert exp == act, f"{src}\n--- notes ---\n{exp}\n--- real ---\n{act}"
    ns["root"].destroy()


for k, (lang, body) in enumerate(blocks):
    if ">>> " in body:
        replay(body)
        done.add(k)
        checked["repl"] += 1


# ---------- 3. Facts and answers outside a runnable block --------------------
def error_of(f):
    try:
        f()
    except Exception as e:  # noqa: BLE001
        return f"{type(e).__name__}: {e}"
    raise AssertionError("expected an error")


assert tk._default_root is None
msg = error_of(tk.BooleanVar)
assert msg == "RuntimeError: Too early to create variable: no default root window" and msg in md
assert error_of(lambda: int("three")).startswith("ValueError") and error_of(lambda: int("")).startswith("ValueError")
nothing = None
assert error_of(lambda: nothing()).startswith("TypeError")

root = tk.Tk()
# 5.2 and 5.3: no command on a label; unplaced widgets have no manager
assert "command" not in tk.Label(root).keys() and "command" in tk.Checkbutton(root).keys()
assert tk.Label(root).winfo_manager() == ""
# 5.5: command=self.add() stores nothing useful; width is accepted
assert not tk.Button(root, command=None).invoke()
# 5.6 misconception and Q4: strings are joined
a, b = tk.Entry(root), tk.Entry(root)
assert a.get() == ""
a.insert(0, "3"), b.insert(0, "4")
assert a.get() + b.get() == "34"
a.delete(0, "end"), b.delete(0, "end"), a.insert(0, "4"), b.insert(0, "5")
assert a.get() + b.get() == "45" and int(a.get()) + int(b.get()) == 9
# 5.7: index table, answer 1, disabled box
box = tk.Text(root)
box.insert("1.0", "Dear sir,\nMomo is cold.")
assert (box.get("1.0"), box.get("2.0"), box.get("2.5")) == ("D", "M", "i")
assert box.get("1.0", "1.0 lineend") == "Dear sir,"
assert box.get("0.0", "end") == box.get("1.0", "end")
assert error_of(lambda: box.get(0)).startswith("TclError: bad text index")
box.delete("1.0", "end")
box.insert("1.0", "Pokhara")
assert box.get("1.0", "1.3") == "Pok" and box.get("1.1") == "o"
box.config(state="disabled")
box.insert("1.0", "x"), box.delete("1.0", "end")
assert box.get("1.0", "end-1c") == "Pokhara" and str(box["font"]) == "TkFixedFont"
# 5.8: set() ticks the box
v = tk.BooleanVar(value=False)
c = tk.Checkbutton(root, variable=v)
v.set(True)
c.invoke()
assert v.get() is False and bool(v)
# Q7 snippet
k = next(i for i, (l, b) in enumerate(blocks) if b.startswith("hostel = tk.BooleanVar"))
out = io.StringIO()
with contextlib.redirect_stdout(out):
    exec(blocks[k][1], {"tk": tk, "root": root})
    exec(blocks[k][1].replace("value=False", "value=True"), {"tk": tk, "root": root})
assert out.getvalue() == "Hostel\n"
done.add(k)
root.destroy()
assert 300 * 0.9 + 20 == 290 and 2 * 150 + 120 + 3 * 35 == 525 and 525 * 0.9 == 472.5
assert (78 + 65) / 2 == 71.5 and 25 * 9 / 5 + 32 == 77 and 28 * 130 == 3640 and 28 * 150 == 4200

# Q14: every mistake named in the model answer, one after another
k = next(i for i, (l, b) in enumerate(blocks) if b.startswith("# tea_buggy.py"))
bug = blocks[k][1]
last = lambda r: r.stderr.rstrip().splitlines()[-1]  # noqa: E731
r, _, _ = run(bug, "tea_buggy.py", "")
assert last(r) == "AttributeError: 'NoneType' object has no attribute 'get'"
step = bug.replace("command=show()", "command=show")
r, _, loops = run(step, "tea_buggy.py", "")
assert r.returncode == 0 and loops == 0                       # mainloop without brackets: ends at once
step = step.replace("root.mainloop", "root.mainloop()")
press = "assert errors_of(find('Total').invoke) == [%r], 'other error'"
r, _, _ = run(step, "tea_buggy.py", press % "AttributeError: 'NoneType' object has no attribute 'get'")
assert r.returncode == 0, r.stderr
step = step.replace("entry = tk.Entry(root).pack()", "entry = tk.Entry(root); entry.pack()").replace(
    'result = tk.Label(root, text="").pack()', 'result = tk.Label(root, text=""); result.pack()')
r, _, _ = run(step, "tea_buggy.py", "put(entry, '3'); find('Total').invoke(); assert result['text'] == 'Rs ' + '3' * 35")
assert r.returncode == 0, r.stderr
step = step.replace("entry.get() * 35", "int(entry.get()) * 35")
r, _, _ = run(step, "tea_buggy.py", "put(entry, '3'); " + press % 'TypeError: can only concatenate str (not "int") to str')
assert r.returncode == 0, r.stderr
done.add(k)

# ---------- 4. Nothing left unchecked ----------------------------------------
unchecked = [b.splitlines()[0] for i, (l, b) in enumerate(blocks) if l != "mermaid" and i not in done]
assert not unchecked, f"code blocks not verified: {unchecked}"
assert md.count("[verify]") == 0
print(f"unit-05.verify.py ({sys.version.split()[0]}, Tk {tk.TkVersion}): all checks passed {checked}")
