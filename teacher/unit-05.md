# Unit 5: Writing GUIs in Python (Tkinter) — Teacher Guide

## At a glance
**Hours:** 5 (five 60-minute sessions). All five should be in the computer lab. If you have only two lab hours, use them for Sessions 3 and 5.

**Learning objectives**
1. Explain event-driven programming and the event loop.
2. Distinguish components from events; choose `command=` or `bind()`.
3. Create a root window and arrange components with `pack()`, `grid()` and frames.
4. Write programs with buttons, entries, text boxes and check buttons.
5. Validate typed numbers and show a clear message in the window.
6. Find and correct the common Tkinter mistakes.
7. Build a small complete application as a class.

**Hardest ideas**
- **The user decides the order, not the file** (5.1, Figure 5.2).
- **`command=f`, not `command=f()`** (5.5, Trap 1).
- **Read an entry inside a handler, not before `mainloop()`** (5.6 misconception).

**Check the lab PCs before Session 1.** Nothing in this unit was run on Windows. The programs were tested on Linux, with code pressing the buttons and the windows kept hidden.
1. In Command Prompt, run `py -m tkinter`. A small test window with a QUIT button should open and show the Tk version (5.1). Do this on **every** PC. If the module is missing, run the Python installer again, choose *Modify*, and tick the option for Tcl/Tk and IDLE.
2. Run `plates.py` (5.6) **by hand**, because the real Enter key press was not tested. Type `12` and press the main Enter key: you should see `Cost: Rs 1,800`. Repeat with `three`, an empty box, `2.5` and `0`, and compare with the table under the program. Also try the Enter key on the number pad. On some systems it is a separate key, `<KP_Enter>`; if it does nothing, tell students to use the main one.
3. Run `canteen_app.py` (5.8) once and check that the columns of the bill line up.

**Run programs from Command Prompt** (`py plates.py`), not only from IDLE. IDLE can hide a missing `mainloop()` (5.3 misconception). Keep the console visible beside the window: errors inside handlers appear only there. Save files as `.py`; a `.pyw` file has no console.

**Language tip:** keep these on the board. *Widget = a thing you see.* *Event = something that happens.* *Handler = the function that answers.* *Parent = the box that contains it.*

## Session plan

### Session 1 (60 min, lab): Events, components and handlers (5.1, 5.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-6 | Retrieval starter: the 3 "Check yourself" questions; Q1 (`hi` and `hi()`) matters most | Before you start |
| 6-10 | Hook: the cashier presses anything, in any order | The big picture |
| 10-20 | Human event loop (see "Common sticking points"), then Figure 5.2 | 5.1 |
| 20-25 | Everyone runs `py -m tkinter` | 5.1, Checking your installation |
| 25-35 | `tiny_loop.py`; then "Your turn": `on_move()` | 5.1 |
| 35-48 | `events.py` with Figure 5.3; the table of `command=` and `bind()`; the slow handler on the interactive page "Events, handlers and the event loop" | 5.2 |
| 48-55 | "Your turn": one handler `add` for both | 5.2 |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min, lab): First program and layout (5.3, 5.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.2 "Check yourself" Q1 | 5.2 |
| 5-18 | Type `namaste.py` in six steps; predict the three console lines; Figure 5.4 | 5.3 |
| 18-23 | Remove `root.mainloop()` and run it from Command Prompt; then the `freeze.py` demo below | 5.3 |
| 23-29 | "Your turn": the Reset button | 5.3 |
| 29-42 | Draw `layout.py` on the board as boxes first, then run it; Figure 5.5 | 5.4 |
| 42-46 | Cause the TclError on purpose: pack one widget and grid one in `root` | 5.4 misconception |
| 46-55 | "Your turn": the login window | 5.4 |
| 55-60 | Exit ticket, Session 2. Homework: 5.4 "Check yourself" | |

### Session 3 (60 min, lab): Buttons and entries (5.5, 5.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.4 "Check yourself" Q1 | 5.4 |
| 5-18 | `counter.py`: why a class? Figure 5.6 | 5.5 |
| 18-23 | ConcepTest 1: vote, pair discussion, re-vote; then run `command_trap.py` | 5.5, Trap 1 |
| 23-27 | Trap 2 at the `>>>` prompt | 5.5, Trap 2 |
| 27-37 | "Your turn": three buttons with `lambda` | 5.5 |
| 37-45 | Entry methods at the `>>>` prompt | 5.6 |
| 45-55 | `plates.py` with Figure 5.7; students try the five inputs of the table | 5.6 |
| 55-60 | Exit ticket, Session 3. Homework: the `average.py` "Your turn" | |

### Session 4 (60 min, lab): Entries, text and check buttons (5.6, 5.7, 5.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.6 "Check yourself" Q3 | 5.6 |
| 5-10 | ConcepTest 2 | 5.6 misconception |
| 10-15 | Remove the `try` from `plates.py`, type `three`, and read the console | 5.6 |
| 15-28 | Text indexes with Figure 5.8 and the `>>>` session; then `feedback.py` | 5.7 |
| 28-33 | ConcepTest 3 | 5.7 |
| 33-45 | `extras.py` with Figure 5.9: pairs fill in the four rows of the table before running | 5.8 |
| 45-50 | ConcepTest 4 | 5.8 misconception |
| 50-55 | Practice Q7, on paper | Q7 |
| 55-60 | Exit ticket, Session 4. Homework: read `canteen_app.py` and mark each method with its job | |

### Session 5 (60 min, lab): The canteen app and unit review (5.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.8 "Check yourself" Q2 | 5.8 |
| 5-17 | Walk through `canteen_app.py`: first the plan, then `make_bill()`, then the class | 5.8, Putting it together |
| 17-40 | In-class activity: "Upgrade the canteen app" (see below) | 5.8 |
| 40-50 | Pairs: Practice Q14 (a), find the mistakes in `tea_buggy.py` | Q14 |
| 50-55 | Exam preview: marking points of Q8 and Q13 | Q8, Q13 |
| 55-60 | Exit ticket, Session 5; set the assignment | |

If you run late, leave `feedback.py` for home, and shorten the activity to Upgrades 1 and 2. The "Sign" and "Show password" tasks ("Your turn" in 5.7 and 5.8) are for fast students or homework.

## ConcepTests
All results checked on Python 3.12 with Tk 8.6.

**ConcepTest 1.** The user presses "Go" once. What appears in the console?
```python
import tkinter as tk

def hi():
    print("hi")

root = tk.Tk()
tk.Button(root, text="Go", command=hi()).pack()
print("ready")
root.mainloop()
```
A. `ready`, `hi`  B. `hi`, `ready`  C. `hi`, `ready`, `hi`  D. an error
**Answer: B.** A: reads `hi()` as if it were `hi`. C: sees that it runs at once, but thinks the button still works; its command is `None`. D: thinks Python refuses the brackets. It does not, which is why the mistake is hard to find.

**ConcepTest 2.** The user types `Sita` and presses "OK". What does the label show?
```python
import tkinter as tk

root = tk.Tk()
entry = tk.Entry(root)
entry.pack()
label = tk.Label(root, text="")
label.pack()
name = entry.get()

def show():
    label.config(text="Hi " + name)

tk.Button(root, text="OK", command=show).pack()
root.mainloop()
```
A. `Hi Sita`  B. `Hi ` and no name  C. nothing; there is a NameError  D. `Hi name`
**Answer: B.** A: thinks `name` stays linked to the box. C: thinks a handler cannot read a global variable. D: confuses the variable with its name in quotes.

**ConcepTest 3.** What does `get()` return?
```python
box.insert("1.0", "momo\ntea")     # box is an empty Text widget
box.get("1.0", "2.1")
```
A. `'momo\nt'`  B. `'momo\nte'`  C. `'momo\n'`  D. `'t'`
**Answer: A.** B: thinks the last index is included. C: counts columns from 1. D: thinks only the line of the second index is read.

**ConcepTest 4.** The box is **not** ticked. What does the handler print?
```python
student = tk.BooleanVar(value=False)     # linked to a check button
def show():
    if student:
        print("10% off")
    else:
        print("full price")
```
A. `full price`  B. `10% off`  C. nothing  D. a TypeError
**Answer: B.** A: thinks the variable object is its value; it needs `student.get()`. C: thinks an unticked box stops the handler. D: thinks Python cannot test such an object.

## In-class activity
**"Upgrade the canteen app"** (23 min, Session 5, pairs at one PC, on a copy of `canteen_app.py`)

Write the upgrades on the board. Pairs change places at the keyboard after each one. Before they type, they must say which part changes: the **data**, the **window** or the **calculation**.

1. **Thukpa, Rs 180 (3 min).** One change in `MENU`. Nothing else.
2. **Take-away box, Rs 20 (12 min).** Add a second check button. The Rs 20 is added once, after the discount, and only if something was ordered. "Clear" must untick it.
3. **Enter key (5 min).** Pressing Enter in any entry shows the bill.

Then test (3 min): 2 veg momo, 1 chowmein, 3 milk tea, 1 thukpa, both boxes ticked. The bill should be:

```text
Veg momo       2      300.00
Chowmein       1      120.00
Milk tea       3      105.00
Thukpa         1      180.00
Discount 10%          -70.50
Take-away box          20.00
Total Rs              654.50
```

**A hidden trap:** this bill has 7 lines, but the `Text` widget has `height=6`, so the total is out of sight. Let students find it, then change it to `height=8`.

The lines that change:

```python
MENU = {"Veg momo": 150, "Chowmein": 120, "Milk tea": 35, "Thukpa": 180}

def make_bill(quantities, is_student, is_takeaway=False):
    ...                                       # as before, then before the total line:
    if is_takeaway and total > 0:
        total += 20
        lines.append(f"{'Take-away box':<16}{20:>12,.2f}")

# in __init__, inside the for loop
            entry.bind("<Return>", self.show_bill)
# in __init__, after the first check button
        self.takeaway = tk.BooleanVar(value=False)
        tk.Checkbutton(root, text="Take-away box (Rs 20)",
                       variable=self.takeaway).pack()
# in show_bill
    def show_bill(self, event=None):
        ...
        self.write(make_bill(quantities, self.student.get(),
                             self.takeaway.get()))
# in clear
        self.takeaway.set(False)
```

Ask at the end: "Why was thukpa so easy?" Because the loop in `__init__` and `make_bill()` both read `MENU`.

## Exit ticket
**Session 1**
1. How many arguments does a handler receive from `command=`, and from `bind()`? *(none; one)*
2. Which event string means the Enter key? *(`"<Return>"`)*

**Session 2**
1. A label is created but never appears. Which step is missing? *(placing it with `pack()` or `grid()`)*
2. How can one window use both `pack()` and `grid()`? *(put the widgets in different frames)*

**Session 3**
1. Correct this: `b = tk.Button(root, text="OK", command=save()).pack()`, when `b` is needed later. *(`b = tk.Button(root, text="OK", command=save)`, then `b.pack()`)*
2. What type does `entry.get()` return? *(always a string)*

**Session 4**
1. Write the call that reads everything the user typed in the Text widget `box`. *(`box.get("1.0", "end-1c")`)*
2. `veg` is a BooleanVar. Write an `if` line that tests whether its box is ticked. *(`if veg.get():`)*

**Session 5**
1. Why is `make_bill()` outside the class, with no widgets in it? *(it can be tested without a window)*
2. Which Tkinter mistake did you make this week, and how did you find it?

## Common sticking points
- **"Which line runs next?"** *Human event loop* (6 min): one student is the loop, and three hold cards: `on_click`, `on_key`, `on_close`. The class calls out events in any order. The loop points to the right card, that student does the action and sits down, and the loop says "waiting". Call "mouse moves": nobody has that card, so nothing happens. Ask one handler to count slowly to 20 while the class calls events; this is a frozen window.
- **The frozen window.** Show it for real. Press "Slow job", then quickly press "Say hi":

  ```python
  # freeze.py - a slow handler stops the whole window
  import time
  import tkinter as tk

  def slow():
      print("slow: start")
      label.config(text="Working...")
      time.sleep(5)
      label.config(text="Done")
      print("slow: end")

  root = tk.Tk()
  label = tk.Label(root, text="Ready")
  label.pack()
  tk.Button(root, text="Slow job", command=slow).pack()
  tk.Button(root, text="Say hi", command=lambda: print("hi")).pack()
  root.mainloop()
  ```

  ```text
  slow: start
  slow: end
  hi
  ```

  The `hi` waits for five seconds, and `Working...` should not appear, because the screen is not redrawn until the handler ends. Here the second press was made by code, not by a mouse, so try it once before class. Windows may write "Not Responding" in the title bar. Unit 8 (threads) deals with this problem.
- **`command=f()`.** `f` is a phone number you give to the button, so that it can call later. `f()` is calling now and giving the button the silence afterwards.
- **`AttributeError: 'NoneType' object has no attribute ...`** In this unit it nearly always means Trap 2. Teach the reflex: look for `.pack()` or `.grid()` at the end of a line that starts with `name =`.
- **"The button does nothing."** Use a fixed routine: read the console first; then look for brackets after `command=`; then put a `print()` in the first line of the handler.
- **`pack()` or `grid()`?** Ask students to draw the window on squared paper first. If things line up in columns, use `grid()`; if they stand in one line, use `pack()`. A frame is a tray: you arrange things on the tray, then put the whole tray on the table.
- **`"1.0"` is not a decimal number.** Read it aloud as "line one, column zero", never "one point zero".
- **The discount grows with each click.** Students change the old total. Show point 3 under `extras.py`: always start again from the original amount.
- **The notes show sketches, not pictures.** Fonts, colours and sizes on the lab PCs will look different. Compare the words and their positions only.

## Assignment idea
**"Hostel gate pass"** (take-home or lab, 1 week)
Write `gate_pass.py` as a class. The window has entries for the name and the number of hours outside (1 to 12), a check button "Going home", a "Make pass" button, a "Clear" button, a status label and a read-only `Text` for the pass. An empty name, text instead of a number, or hours outside the range give a clear message and no pass. The Enter key also makes the pass. The text of the pass is built by a separate function that uses no widgets.
- Submit the program, a sketch of the window, and a component tree like Figure 5.5.
- Add a table of at least five test inputs with the message or pass each one gave.
- In 60-100 words: where did you use `command=` and where `bind()`, and why?

**Rubric (10 marks):** layout with frames, with no mixing in one parent (2); class with handlers connected correctly (2); validation with messages (2); separate function and read-only `Text` updated correctly (2); test table and component tree (1); explanation (1).
