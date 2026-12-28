# Unit 5: Writing GUIs in Python (Tkinter)

## Learning objectives
By the end of this unit you will be able to:

1. Explain event-driven programming and the work of the event loop. *(Understand)*
2. Distinguish components from events, and choose between `command=` and `bind()`. *(Understand, Analyse)*
3. Create a root window and arrange components with `pack()`, `grid()` and frames. *(Apply)*
4. Write programs with buttons, entries, text boxes and check buttons. *(Apply)*
5. Validate typed numbers with `try`/`except` and show a clear message in the window. *(Apply)*
6. Find and correct the common Tkinter mistakes. *(Analyse, Evaluate)*
7. Build a small complete application as a class. *(Create)*

## Before you start
You should already know:

- Functions, default parameters and `lambda` (Python I, Unit 5).
- Dictionaries (Python I, Unit 6); `.items()` and `enumerate()` (Unit 1).
- Classes, `__init__` and `self` (Unit 2, classes).
- `try`/`except` and ValueError (Unit 3, exception handling).
- Format specifications such as `,.2f` (Unit 1, output formatting).

::: check
1. `def hi(): print("Hi")` is defined. What is the difference between `hi` and `hi()`?
2. What error does `int("three")` raise, and how do you stop it from ending the program?
3. Inside a class, why do we write `self.count = 0` and not `count = 0` in `__init__`?
:::

## The big picture
In Unit 1 the canteen bill was printed in the console. The cashier wants boxes to type in, a tick box for the student discount and a "Total" button she can press at any time, in any order.

Until now *your program* decided what happened next. In a window program, *the user* decides, and your code must be ready to answer. This unit teaches that way of thinking, then four components, and ends with a complete canteen bill application.

```mermaid
%% caption: Figure 5.1 — Concept map of Unit 5
mindmap
  root((Tkinter GUI))
    Events
      Event loop
      command=
      bind
    Root window
      pack
      grid
      Frames
    Components
      Button
      Entry
      Text
      Check button
    Canteen bill app
```

## 5.1 Introduction
A program with `input()` asks for the name, then the quantity, then prints. What if the user wants to change the name after typing the quantity? In the console it is too late. In a window it is just a click. How can a program wait for *anything*?

::: definition
A **GUI** (graphical user interface) is a way to use a program through windows, buttons and boxes instead of typed commands.

**Tkinter** is the module in Python's standard library for making GUIs. It uses **Tk**, a separate GUI toolkit (a ready-made set of window parts).

An **event** is something that happens while the program runs, such as a mouse click, a key press or the closing of a window.

**Event-driven programming** is a style in which the program waits for events and runs a chosen function when each event happens.

The **event loop** is the loop, inside Tkinter, that waits for the next event and calls the function connected to it. It runs until the window is closed.
:::

In plain words: the event loop is like a waiter. He waits; when a customer calls, he does that job, then waits again.

```mermaid
%% caption: Figure 5.2 — The event loop
flowchart TD
  A[Wait for next event] --> B{Window closed?}
  B -->|Yes| E[Loop ends]
  B -->|No| C{Function connected?}
  C -->|Yes| D[Run the function]
  C -->|No| A
  D --> A
```

| Criterion | Console program | GUI program |
|---|---|---|
| Who decides the order | the program | the user |
| Input | `input()` stops and waits | typed in boxes at any time |

### Checking your installation
Tkinter comes with Python on Windows. Test it in Command Prompt with `py -m tkinter` (on Linux, `python3 -m tkinter`). A small test window with a QUIT button should open and show the Tk version. If Linux says there is no module named `tkinter`, install it with `sudo apt install python3-tk` (Ubuntu). The Tk version may be 8.6 or 9.0; every example here was run on both.

Every program starts with `import tkinter as tk`, so each Tkinter name is written `tk.something`. Never name your own file `tkinter.py`: Python would import it instead.

::: {.example title="An event loop without a window"}
In this small model, the "events" come from a list. A function that answers an event is called a **handler** (more in 5.2).

```python
# tiny_loop.py - a model of an event loop
def on_click():
    print("  handler: add one momo")

def on_key():
    print("  handler: read the key")

handlers = {"click": on_click, "key": on_key}     # event name -> function
for event in ["click", "move", "key", "close"]:
    print("Event:", event)
    if event == "close":
        break
    if event in handlers:
        handlers[event]()
print("Loop ended")
```

```text
Event: click
  handler: add one momo
Event: move
Event: key
  handler: read the key
Event: close
Loop ended
```

1. **The dict stores functions, not results:** `on_click` has no brackets, so nothing runs when the dict is made.
2. **The loop calls the function** later with `handlers[event]()`, only when its event happens.
3. **An event with no function** (`move`) is ignored. **`close`** ends the loop.
:::

::: try
Add a function `on_move()` that prints `  handler: show a tip`, connect it to `"move"`, and use the events `["move", "click", "close"]`. Step 1: write `def on_move():`. Step 2: add it to `handlers`. Give the output.
:::

::: misconception
"The functions run in the order I wrote them in the file." In a console program that is almost true. In a GUI, the file only *connects* functions to events; the user's actions decide which one runs, when, and how many times.
:::

::: keyidea
A GUI program sets up its window, then waits in an event loop; each event runs the function connected to it.
:::

::: check
1. Why can a GUI program not simply call `input()` for each value?
2. In Figure 5.2, what happens when the user moves the mouse but no function is connected to that event?
3. In `tiny_loop.py`, what would change if the dict were written `{"click": on_click(), "key": on_key}`?
:::

## 5.2 Components and Events
In any phone app you see *things* (buttons, boxes) and *do* things (tap, type). How does a program join the two?

::: definition
A **component**, called a **widget** in Tkinter, is one visible part of a window, such as a label, button or box. It is an object made from a class: `tk.Button` is a class, and each button is an object.

The **parent** of a widget is the window or widget that contains it. It is always the first argument.

A **handler** (or **callback**) is a function that the event loop calls when an event happens.

An **event object** is the object Tkinter passes to a handler connected with `bind()`. It holds details such as the mouse position.
:::

| Widget | Shows | Topic |
|---|---|---|
| `Label` | text the user cannot edit | 5.3 |
| `Frame` | nothing itself; holds other widgets | 5.4 |
| `Button` | a button to press | 5.5 |
| `Entry` | a box for one line of typing | 5.6 |
| `Text` | a box for many lines | 5.7 |
| `Checkbutton` | a tick box: on or off | 5.8 |

### Two ways to connect a handler
**`command=`** is an option of some widgets, such as buttons and check buttons. It means "when this widget is used". The handler gets **no** argument.

**`widget.bind(event, handler)`** works on every widget and for any event. The handler gets **one** argument, the event object. The event is written as a string in angle brackets:

| Event string | Happens when |
|---|---|
| `"<Button-1>"` | the left mouse button is pressed on the widget |
| `"<Double-Button-1>"` | the left button is double-clicked |
| `"<Return>"` | the Enter key is pressed |
| `"<Key>"` | any key is pressed |
| `"<Enter>"` | the mouse pointer moves onto the widget (**not** the Enter key) |

Key events go only to the widget that is being typed in (it has the **focus**, topic 5.6), so `"<Return>"` is normally bound to an entry.

| Criterion | `command=` | `bind()` |
|---|---|---|
| Works on | buttons, check buttons and a few others | every widget |
| Reacts to | the widget's main action | any mouse or key event |
| Handler receives | nothing | an event object |
| Use it for | normal button presses | Enter key, double click, clicks on a label |

```mermaid
%% caption: Figure 5.3 — From component and event to handler
flowchart LR
  B[Button] -->|"pressed, command="| H1["add()"]
  L[Label] -->|"&lt;Button-1&gt;, bind"| H2["clicked(event)"]
```

::: {.example title="One button and one clickable label"}
```python
# events.py - one handler for command=, one for bind()
import tkinter as tk

def add():                         # command= passes nothing
    print("Button pressed")

def clicked(event):                # bind() passes an event object
    print("Label clicked at x =", event.x, "y =", event.y)

root = tk.Tk()
root.title("Events")
label = tk.Label(root, text="Veg momo Rs 150")
label.pack()
label.bind("<Button-1>", clicked)
button = tk.Button(root, text="Add", command=add)
button.pack()
root.mainloop()
```

```text
+- Events --------------+
|    Veg momo Rs 150    |
|        [ Add ]        |
+-----------------------+
```

The user clicks the label, then presses the button. The console shows:

```text
Label clicked at x = 12 y = 5
Button pressed
```

1. **Create** each widget with its parent, `root`, first. `pack()` puts it in the window (topic 5.4).
2. **Connect:** `clicked` and `add` are given without brackets.
3. **Coordinates** are in **pixels** (the tiny dots of the screen), counted from the top-left corner of the label. Yours will depend on where you click.
:::

The windows in these notes are drawn as sketches: `[ Add ]` is a button, `|3____|` a box to type in, and `[x]` or `[ ]` a check button.

::: {.interactive file="event-loop.html"}
Suppose `add()` in `events.py` is slow: it sleeps for 4 seconds before it prints. The user presses Add and then clicks the label twice. Predict what the console shows during the 4 seconds, and after them. Tick "add() is slow" on the page and try it.
:::

::: try
Write one handler `add` that works for both the button's `command=` and a click on the label. Step 1: `command=` passes nothing and `bind()` passes one argument, so the parameter needs a default value. Step 2: complete `def add(event=...):`, and connect it in both places.
:::

::: misconception
"A handler for `bind()` is the same as one for `command=`." If you bind `add()` from `events.py`, each click gives `TypeError: add() takes 0 positional arguments but 1 was given`, because Tkinter passes the event object.
:::

::: keyidea
A widget is what the user sees, an event is what the user does, and a handler is your function that joins the two.
:::

::: check
1. Which is the widget, which is the event and which is the handler in `box.bind("<Return>", save)`?
2. You want something to happen when a user presses the Enter key. What goes wrong if you use `"<Enter>"`?
3. Would you use `command=` or `bind()` for a double click on a label? Why?
:::

## 5.3 An Example GUI
What is the smallest program that opens a window and reacts to you? It has six steps, and every GUI in this unit has the same six.

::: definition
**`mainloop()`** is the method of the window that starts the event loop. The program stays on that line until the window is closed.

An **option** is a setting of a widget, such as `text`. Give it when you create the widget, or change it later with **`widget.config(option=value)`**. Read it with `widget["text"]`.
:::

::: {.example title="A first complete program"}
```python
# namaste.py - a first complete GUI
import tkinter as tk                                     # step 1

def greet():                                             # step 2
    message.config(text="Namaste, class!")
    print("greet() ran")

root = tk.Tk()                                           # step 3
root.title("First GUI")
message = tk.Label(root, text="Press the button")        # step 4
button = tk.Button(root, text="Say namaste", command=greet)
message.pack()                                           # step 5
button.pack()
print("Before mainloop()")
root.mainloop()                                          # step 6
print("Window closed")
```

Before and after the press:

```text
+- First GUI -----------+
|   Press the button    |
|    [ Say namaste ]    |
+-----------------------+
```

```text
+- First GUI -----------+
|    Namaste, class!    |
|    [ Say namaste ]    |
+-----------------------+
```

The console, after one press and then closing the window:

```text
Before mainloop()
greet() ran
Window closed
```

1. **Import** the module. 2. **Define the handlers.** 3. **Create the root window.**
4. **Create the widgets**, connecting each handler. 5. **Place** every widget; a widget that is not placed is never shown. 6. **Start the event loop.**

`greet()` can use `message` although `message` is created later in the file. The name is looked up only when `greet()` runs, and by then it exists. `"Window closed"` proves that `mainloop()` holds the program until the window closes.
:::

```mermaid
%% caption: Figure 5.4 — What happens when the button is pressed
sequenceDiagram
  participant U as User
  participant L as Event loop
  participant H as greet()
  participant M as Label
  L->>L: wait for an event
  U->>L: presses the button
  L->>H: call greet()
  H->>M: config(text=...)
  H-->>L: return
  L->>L: wait again
```

The screen is redrawn only while the event loop is waiting. So a handler must finish quickly: `time.sleep(10)` or a very long loop inside a handler makes the whole window "freeze".

::: try
Add a second button, "Reset", that puts back the text `Press the button`. Step 1: write `def reset():` with one `config()` call. Step 2: create and pack the button before `mainloop()`.
:::

::: misconception
"My program has no error, but no window appears, so Tkinter is broken." Most often `root.mainloop()` is missing. A script then reaches its last line and ends, and the window is destroyed before you can see it. (In IDLE the window may stay open, which hides the mistake.) `root.mainloop` without brackets has the same effect.
:::

::: keyidea
Import, define handlers, create the root, create widgets, place them, call `mainloop()`: every Tkinter program has these six steps.
:::

::: check
1. A button was created, but it does not appear in the window and there is no error. Which step was forgotten?
2. Why is `"Window closed"` not printed straight after `"Before mainloop()"`?
3. A handler contains a loop that takes 30 seconds. What does the user see?
:::

## 5.4 The root Component
A form needs labels on the left, boxes on the right and buttons at the bottom. Where do they all live, and who decides their positions?

::: definition
The **root window** (root component) is the main window, created by `tk.Tk()`. Every other widget is inside it, directly or through another widget. A program creates it **once**.

A **geometry manager** is the part of Tk that decides the place and size of widgets in their parent. The two we use are **`pack()`**, which stacks widgets along a side, and **`grid()`**, which puts them in rows and columns.

A **Frame** is an empty widget used as a container to group other widgets.
:::

| Method of the root | Effect |
|---|---|
| `root.title("Bill")` | text in the title bar |
| `root.geometry("300x200")` | width x height in pixels (letter x) |
| `root.resizable(False, False)` | user cannot change width or height |
| `root.destroy()` | close the window and end the loop |

### pack() and grid()

| Criterion | `pack()` | `grid()` |
|---|---|---|
| Idea | one after another along a side | a table of cells |
| Main options | `side="top"` (default), `"bottom"`, `"left"`, `"right"` | `row=`, `column=` (from 0) |
| Stretching | `fill="x"` fills the width | `sticky="w"` holds to the west (left) side of the cell |
| Across cells | not possible | `columnspan=2` covers two columns |
| Space outside | `padx=`, `pady=` in pixels | `padx=`, `pady=` in pixels |
| Best for | a few widgets in a line | forms with labels and boxes |

**The rule: never use `pack()` and `grid()` for widgets with the same parent.** Each manager wants to control the whole parent. To use both, put the widgets in different frames.

::: {.example title="A form with grid above a row of buttons with pack"}
```python
# layout.py - grid inside one frame, pack inside another
import tkinter as tk

root = tk.Tk()
root.title("Hostel form")

form = tk.Frame(root)                  # frame 1: its children use grid
form.pack(padx=10, pady=10)
tk.Label(form, text="Name").grid(row=0, column=0, sticky="w")
tk.Entry(form).grid(row=0, column=1)
tk.Label(form, text="Room no.").grid(row=1, column=0, sticky="w")
tk.Entry(form).grid(row=1, column=1)

bar = tk.Frame(root)                   # frame 2: its children use pack
bar.pack()
tk.Button(bar, text="Save").pack(side="left", padx=5)
tk.Button(bar, text="Close", command=root.destroy).pack(side="left", padx=5)

root.mainloop()
```

```text
+- Hostel form ---------------+
|  Name      |______________| |
|  Room no.  |______________| |
|     [ Save ]  [ Close ]     |
+-----------------------------+
```

1. **`root` has two children**, `form` and `bar`, both placed with `pack()`.
2. **`form` has four children**, all placed with `grid()`: labels in column 0, boxes in column 1. `sticky="w"` lines the labels up on the left.
3. **`bar` has two children**, packed from the left. No parent mixes managers.
:::

```mermaid
%% caption: Figure 5.5 — The component tree of layout.py
flowchart TD
  R["root (Tk)"] -->|pack| F["form (Frame)"]
  R -->|pack| B["bar (Frame)"]
  F -->|grid| L1["Label Name"]
  F -->|grid| E1[Entry]
  F -->|grid| L2["Label Room no."]
  F -->|grid| E2[Entry]
  B -->|pack| S["Button Save"]
  B -->|pack| C["Button Close"]
```

::: try
Make a login window using only `grid()`: "Username" and an entry in row 0, "Password" and an entry in row 1, and a "Login" button in row 2 across both columns. Step 1: `tk.Label(root, text="Username").grid(row=0, column=0)`. Complete the other four widgets.
:::

::: misconception
"I can pack the title and grid the rest in the same window." Tk refuses:

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> tk.Label(root, text="Hostel form").pack()
>>> tk.Entry(root).grid(row=0, column=0)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
_tkinter.TclError: cannot use geometry manager grid inside . which already has slaves managed by pack
```

Python also prints a few lines from inside the `tkinter` module, left out here; read the last line first. The `.` is Tk's name for the root window. Tk 9.0 words it differently (`pack is already managing its content windows`). Put the grid widgets in a frame.
:::

::: keyidea
One root window holds everything; inside each parent choose either `pack()` or `grid()`, never both, and use frames to combine them.
:::

::: check
1. In `layout.py`, why is it allowed that `form` is packed while its labels use `grid()`?
2. Which geometry manager would you choose for a calculator's number keys, and why?
3. What does `root.destroy()` do to the event loop?
:::

## 5.5 Adding a Button
The canteen wants to count plates: `+` adds one, `-` removes one, and the count must never go below zero. How does a button remember and control that?

::: definition
A **`Button`** is a widget that the user presses to run a handler, given by its `command` option.

The **state** of a widget says whether it can be used: `"normal"` (usable) or `"disabled"` (grey; it does not react).
:::

| Option or method | Meaning |
|---|---|
| `text="Add"` | the words on the button |
| `command=add` | the handler, without brackets |
| `width=10` | width in characters |
| `state="disabled"` | switch the button off |
| `button.config(...)` | change options later |
| `button.invoke()` | run the command from code, as if pressed |

### Keeping data between presses
A handler is a function, so its local variables disappear when it ends. The count must live somewhere else. A global variable works, but a **class** is cleaner: the data and widgets are attributes, and the handlers are methods (Unit 2).

::: {.example title="A plate counter as a class"}
```python
# counter.py - a plate counter written as a class
import tkinter as tk

class PlateCounter:
    def __init__(self, root):
        self.count = 0
        self.label = tk.Label(root, text="Plates: 0")
        self.label.pack()
        self.minus = tk.Button(root, text="-", width=5, state="disabled",
                               command=self.remove)
        self.minus.pack(side="left")
        self.plus = tk.Button(root, text="+", width=5, command=self.add)
        self.plus.pack(side="left")

    def add(self):
        self.count += 1
        self.refresh()

    def remove(self):
        self.count -= 1
        self.refresh()

    def refresh(self):
        self.label.config(text=f"Plates: {self.count}")
        self.minus.config(state="normal" if self.count > 0 else "disabled")

root = tk.Tk()
root.title("Counter")
app = PlateCounter(root)
root.mainloop()
```

After two presses of `+`:

```text
+- Counter ---------+
|     Plates: 2     |
|  [  -  ] [  +  ]  |
+-------------------+
```

1. **`__init__`** stores the count and makes the widgets. `self.` keeps them available to every method.
2. **`command=self.add`** gives the method itself, without brackets.
3. **`refresh()`** is the only place that updates the window, so the label and the `-` button always match `self.count`.
:::

```mermaid
%% caption: Figure 5.6 — States of the minus button
stateDiagram-v2
  [*] --> Disabled: count is 0
  Disabled --> Normal: + pressed
  Normal --> Normal: + or -, count above 0
  Normal --> Disabled: - pressed, count becomes 0
```

### A handler that needs a value
`command=` passes nothing. To pass a value, wrap the call in a `lambda`: `command=lambda: add_plates(5)`. The lambda is the handler; `add_plates(5)` runs only when the button is pressed.

### Two famous traps

::: {.misconception title="Trap 1: command=f() instead of command=f"}
With brackets, Python calls the function *immediately*, while creating the button, and stores its result, `None`, as the command:

```python
# command_trap.py - brackets call the function at once
import tkinter as tk

def greet():
    print("greet() ran")

root = tk.Tk()
bad = tk.Button(root, text="Bad", command=greet())     # wrong
bad.pack()
good = tk.Button(root, text="Good", command=greet)     # right
good.pack()
print("Window is ready")
root.mainloop()
```

The user now presses "Bad", then "Good":

```text
greet() ran
Window is ready
greet() ran
```

The first line came before the window was ready. Pressing "Bad" did nothing. The same rule gave `key=len`, not `key=len()`, in `sorted()` (Python I, Unit 5).
:::

::: {.misconception title="Trap 2: storing the result of pack()"}
`pack()` and `grid()` return `None`, so this variable does not hold a button:

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> save = tk.Button(root, text="Save").pack()
>>> print(save)
None
>>> save.config(state="disabled")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'NoneType' object has no attribute 'config'
```

Use two lines: `save = tk.Button(root, text="Save")`, then `save.pack()`. The one-line form is fine only if you never need the widget again, as with the labels in `layout.py`.
:::

::: try
Rewrite the counter with one method `change(self, n)` and three buttons: `-1`, `+1` and `+5`. Step 1: `change` adds `n` to `self.count`, but not below 0: `self.count = max(0, self.count + n)`. Step 2: the first button has `command=lambda: self.change(-1)`. Write the rest.
:::

::: keyidea
Give `command=` the function itself, create and place a widget on separate lines if you need it later, and keep data in a class.
:::

::: check
1. A student writes `command=self.add()`. The label shows `Plates: 1` before anything is pressed, and the button is dead. Explain both effects.
2. What is the difference between `command=lambda: add_plates(5)` and `command=add_plates(5)`?
3. Why would `count = 0` *inside* the handler `add()` make a counter that never passes 1?
:::

## 5.6 Entry Widgets
The cashier types `3` plates. Then someone types `three`, or presses the button with an empty box. A good program gives an answer to all of them, and never crashes.

::: definition
An **`Entry`** is a widget in which the user types **one line** of text.

**Validation** is checking that input is sensible before using it.
:::

| Method | Effect |
|---|---|
| `entry.get()` | returns the text, always a **string** |
| `entry.insert(index, text)` | puts `text` in before position `index` (0 is the start) |
| `entry.delete(first, last)` | removes characters from `first` up to, not including, `last` |
| `entry.focus_set()` | gives it the **focus**: what is typed now goes to this widget |

`"end"` means the position after the last character, so `entry.delete(0, "end")` empties the box. The option `show="*"` hides a password. Try it at the `>>>` prompt:

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> entry = tk.Entry(root)
>>> entry.pack()
>>> entry.insert(0, "25")
>>> entry.insert("end", "0")
>>> entry.get()
'250'
>>> entry.get() + 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: can only concatenate str (not "int") to str
>>> int(entry.get()) + 1
251
>>> entry.delete(0, "end")
>>> entry.get()
''
```

`get()` is like `input()`: convert with `int()` or `float()` before you calculate. An empty box gives `''`, and `int('')` raises a ValueError, so it is caught in the same way as letters.

::: {.example title="Validating the number of plates"}
```python
# plates.py - read a whole number safely and show the cost
import tkinter as tk

RATE = 150

def show_cost(event=None):             # works for command= and bind()
    try:
        plates = int(entry.get())
    except ValueError:
        result.config(text="Type a whole number, like 3")
        return
    if plates < 1:
        result.config(text="Order at least 1 plate")
        return
    result.config(text=f"Cost: Rs {plates * RATE:,}")

root = tk.Tk()
root.title("Momo")
tk.Label(root, text="Plates of veg momo:").pack()
entry = tk.Entry(root, width=10)
entry.pack()
entry.bind("<Return>", show_cost)      # Enter key
entry.focus_set()
tk.Button(root, text="Show cost", command=show_cost).pack()
result = tk.Label(root, text="")
result.pack()
root.mainloop()
```

```text
+- Momo ----------------------+
|     Plates of veg momo:     |
|        |12________|         |
|        [ Show cost ]        |
|       Cost: Rs 1,800        |
+-----------------------------+
```

| Typed | Message |
|---|---|
| `12` | Cost: Rs 1,800 |
| `three` | Type a whole number, like 3 |
| (empty) | Type a whole number, like 3 |
| `2.5` | Type a whole number, like 3 |
| `0` | Order at least 1 plate |

1. **Read inside the handler**, because the text exists only after the user has typed.
2. **`try` covers only the conversion.**
3. **Then check the range.** `0` and `-4` are whole numbers, so `int()` accepts them; `if` must reject them.
4. **`event=None`** lets the same handler serve the button and the Enter key.
:::

```mermaid
%% caption: Figure 5.7 — Validating an Entry in show_cost()
flowchart TD
  A["entry.get()"] --> B{"int() works?"}
  B -->|No| C[Ask for whole number]
  B -->|Yes| D{Below 1?}
  D -->|Yes| E[Ask for 1 or more]
  D -->|No| F[Show the cost]
```

If you forget the `try`, the window does **not** close. Tkinter prints `Exception in Tkinter callback` and the traceback in the console, and goes on waiting. The user sees only a button that does nothing, so watch the console while you test.

::: try
Make a window with two entries, for marks in Python and Maths, and an "Average" button. Show `Average: 71.50`, or `Type numbers only` if either box is wrong. Step 1: in `try`, convert both with `float()`. Step 2: one `except ValueError` serves both. Write the program and test it with 78 and 65.
:::

::: misconception
"I can read the entry right after I create it." With `name = entry.get()` placed before `mainloop()`, the window has not been used yet, so `name` is always `''`. Call `get()` inside a handler. A second mistake: `a.get() + b.get()` with 3 and 4 typed gives `'34'`, not 7, because both are strings.
:::

::: keyidea
Read an `Entry` inside a handler, remember that `get()` gives a string, and convert it inside `try`/`except`.
:::

::: check
1. Which values would still be accepted wrongly if you removed the `if plates < 1` test from `plates.py`?
2. Write the two lines that replace whatever is in `entry` with `1`.
3. A button "does nothing" when pressed. Where should you look first, and why?
:::

## 5.7 Text Widgets
A complaint to the hostel warden needs several lines. An `Entry` has only one. The `Text` widget has many, so a position now needs two numbers.

::: definition
A **`Text`** is a widget for **many lines** of text.

A **text index** is a position written as the string `"line.column"`. Lines count from **1**; columns count from **0**. So `"1.0"` is the very first character.
:::

Suppose the box holds `Dear sir,` on line 1 and `Momo is cold.` on line 2:

| Index | Meaning | Here |
|---|---|---|
| `"1.0"` | line 1, column 0: the start | `D` |
| `"2.0"` | line 2, first character | `M` |
| `"2.5"` | line 2, sixth character | `i` |
| `"end"` | just after the newline that Tk always keeps at the end | – |
| `"end-1c"` | one character before `"end"` (`c` = character) | – |

```mermaid
%% caption: Figure 5.8 — Reading a text index
flowchart LR
  A["'2.5'"] --> B["line 2 (counted from 1)"]
  A --> C["column 5 (counted from 0)"]
  B --> D["character 'i'"]
  C --> D
```

`get(first, last)`, `insert(index, text)` and `delete(first, last)` work as in `Entry`, but with these indexes. The character at `last` is not included.

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> box = tk.Text(root, width=30, height=4)
>>> box.pack()
>>> box.insert("1.0", "Dear sir,\nMomo is cold.")
>>> box.get("2.0", "2.4")
'Momo'
>>> box.get("1.0", "end")
'Dear sir,\nMomo is cold.\n'
>>> box.get("1.0", "end-1c")
'Dear sir,\nMomo is cold.'
>>> box.delete("1.0", "2.0")
>>> box.get("1.0", "end-1c")
'Momo is cold.'
```

**Why `"end-1c"`?** A Text widget always keeps one newline of its own at the end. `get("1.0", "end")` includes it, although the user never typed it. `"end-1c"` leaves it out.

**Read-only output.** With `state="disabled"` the user cannot type in the box, but `insert()` and `delete()` in your code are *also ignored*, without any error. Set it to `"normal"`, change the text, then set it back to `"disabled"`.

| Criterion | `Entry` | `Text` |
|---|---|---|
| Lines | one | many |
| Index | one number: `0` | `"line.column"`: `"1.0"` |
| Get everything | `entry.get()` | `box.get("1.0", "end-1c")` |
| Clear | `entry.delete(0, "end")` | `box.delete("1.0", "end")` |
| Size options | `width` | `width` and `height` (characters, lines) |

::: {.example title="A feedback box with a word count"}
```python
# feedback.py - count the words in a Text widget
import tkinter as tk

def count_words():
    words = box.get("1.0", "end-1c").split()
    status.config(text=f"Words: {len(words)}")

def clear():
    box.delete("1.0", "end")
    status.config(text="Words: 0")

root = tk.Tk()
root.title("Feedback")
box = tk.Text(root, width=30, height=4)
box.pack()
tk.Button(root, text="Count", command=count_words).pack()
tk.Button(root, text="Clear", command=clear).pack()
status = tk.Label(root, text="Words: 0")
status.pack()
root.mainloop()
```

```text
+- Feedback -----------------------+
| |Dear sir,                     | |
| |Momo is cold.                 | |
| |                              | |
| |                              | |
|            [ Count ]             |
|            [ Clear ]             |
|             Words: 5             |
+----------------------------------+
```

1. **Read all the text** from `"1.0"` to `"end-1c"`.
2. **`split()`** with no argument cuts at spaces *and* newlines (Unit 1), so words on every line are counted: 2 + 3 = 5.
:::

::: try
Add a "Sign" button to `feedback.py` that adds a new last line, `- A student`. Step 1: the position is `"end"`. Step 2: the text must start with a newline, `\n`. Write the handler.
:::

::: misconception
"The first character is at `"0.0"`, or at `0`." Lines start at 1, so write `"1.0"`. Tk quietly treats `"0.0"` as `"1.0"`, so it seems to work, but there is no line 0. The number `0` gives `TclError: bad text index`. The index is a *string*: `"1.10"` means column 10, not column 1.
:::

::: keyidea
A `Text` index is the string `"line.column"`, lines from 1 and columns from 0; read everything with `get("1.0", "end-1c")`.
:::

::: check
1. A box holds `Pokhara` on line 1. What does `box.get("1.0", "1.3")` return?
2. Nothing has been typed, but `len(box.get("1.0", "end"))` is 1. Why?
3. A program calls `bill.insert("1.0", "Total")` and nothing appears, with no error. Give a likely cause and the fix.
:::

## 5.8 Check buttons
"Student discount?" "Take-away box?" Each is a yes/no question, and the customer may want both, one or neither. How does a tick become a value in Python?

::: definition
A **check button** (`Checkbutton`) is a widget with a small box that is on (ticked) or off.

A **control variable** is a special Tkinter object that holds a value shared with a widget: when one changes, so does the other. **`BooleanVar`** holds True or False; **`IntVar`** holds a whole number (a check button sets it to 1 or 0).
:::

```mermaid
%% caption: Figure 5.9 — A control variable links the widget and your code
flowchart LR
  U[User ticks] --> C[Checkbutton]
  C <-->|"variable="| V[BooleanVar]
  V -->|"get()"| P[Your code]
  P -->|"set()"| V
```

Make the variable **after** `tk.Tk()`, give it to the widget with `variable=`, and read it with `get()`. `set(True)` ticks the box from code. `command=` is optional: give a handler if something should happen at each tick.

A `BooleanVar` suits an `if` test; an `IntVar` suits arithmetic, such as `20 * box.get()`.

::: {.example title="Discount and take-away box"}
The bill is Rs 300. A student gets 10% off; a take-away box then adds Rs 20.

```python
# extras.py - two check buttons change the amount to pay
import tkinter as tk

def show():
    total = 300
    if student.get():
        total = total * 0.9
    total = total + 20 * box.get()
    label.config(text=f"Pay: Rs {total:.2f}")

root = tk.Tk()
root.title("Extras")
student = tk.BooleanVar(value=False)
box = tk.IntVar(value=0)
tk.Checkbutton(root, text="Student (10% off)", variable=student,
               command=show).pack()
tk.Checkbutton(root, text="Take-away box (Rs 20)", variable=box,
               command=show).pack()
label = tk.Label(root, text="Pay: Rs 300.00")
label.pack()
root.mainloop()
```

```text
+- Extras --------------------+
|    [x] Student (10% off)    |
|  [x] Take-away box (Rs 20)  |
|       Pay: Rs 290.00        |
+-----------------------------+
```

| Student | Box | Working | Pay |
|---|---|---|---|
| no | no | 300 | Rs 300.00 |
| yes | no | 300 × 0.9 | Rs 270.00 |
| no | yes | 300 + 20 | Rs 320.00 |
| yes | yes | 300 × 0.9 + 20 | Rs 290.00 |

1. **One variable for each check button**, because the two answers are independent.
2. **`command=show`** recalculates at every tick, so no "Total" button is needed.
3. **Start from 300 each time.** Changing the old total instead would take 10% off again at every click.
:::

::: try
Make a password entry (`show="*"`) with a check button "Show password". When it is ticked, the password can be read. Step 1: `visible = tk.BooleanVar(value=False)`. Step 2: the handler sets the entry's `show` option to `""` if `visible.get()`, else to `"*"`.
:::

::: misconception
"`if student:` tests whether the box is ticked." `student` is the variable *object*, and an object like this always counts as true. You need its value:

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> student = tk.BooleanVar(value=False)
>>> bool(student)
True
>>> student.get()
False
```

A second mistake is making the variable before the root window: `RuntimeError: Too early to create variable: no default root window`.
:::

### Putting it together: the canteen bill app
Now build what the cashier asked for. Plan first:

- **Components:** one entry for each item, a check button, two buttons, a status label for messages, and a read-only `Text` for the bill.
- **Layout:** the items in a frame with `grid()`; everything else with `pack()`.
- **Events:** "Total" → `show_bill`, "Clear" → `clear`.
- **Calculation:** in a separate function, `make_bill()`, that knows nothing about windows. You can test it without opening one.

```python
# canteen_app.py - a complete canteen bill application
import tkinter as tk

MENU = {"Veg momo": 150, "Chowmein": 120, "Milk tea": 35}

def make_bill(quantities, is_student):
    """Return the bill as text. No widgets here."""
    lines = []
    total = 0
    for item, qty in quantities.items():
        if qty > 0:
            amount = qty * MENU[item]
            total += amount
            lines.append(f"{item:<12}{qty:>4}{amount:>12,.2f}")
    if is_student and total > 0:
        discount = total * 0.10
        total -= discount
        lines.append(f"{'Discount 10%':<16}{-discount:>12,.2f}")
    lines.append(f"{'Total Rs':<16}{total:>12,.2f}")
    return "\n".join(lines)

class CanteenApp:
    def __init__(self, root):
        form = tk.Frame(root)                         # this frame uses grid
        form.pack(padx=10, pady=5)
        self.entries = {}
        for row, (item, price) in enumerate(MENU.items()):
            label = tk.Label(form, text=f"{item} (Rs {price})")
            label.grid(row=row, column=0, sticky="w")
            entry = tk.Entry(form, width=5)
            entry.insert(0, "0")
            entry.grid(row=row, column=1)
            self.entries[item] = entry

        self.student = tk.BooleanVar(value=False)
        tk.Checkbutton(root, text="Student (10% off)",
                       variable=self.student).pack()
        tk.Button(root, text="Total", command=self.show_bill).pack()
        tk.Button(root, text="Clear", command=self.clear).pack()
        self.status = tk.Label(root, text="")
        self.status.pack()
        self.bill = tk.Text(root, width=30, height=6, state="disabled")
        self.bill.pack()

    def write(self, text):
        """Replace the text in the read-only bill."""
        self.bill.config(state="normal")
        self.bill.delete("1.0", "end")
        self.bill.insert("1.0", text)
        self.bill.config(state="disabled")

    def show_bill(self):
        self.write("")                                # remove the old bill
        quantities = {}
        for item, entry in self.entries.items():
            try:
                qty = int(entry.get())
            except ValueError:
                self.status.config(text=f"{item}: type a whole number")
                return
            if qty < 0:
                self.status.config(text=f"{item}: cannot be negative")
                return
            quantities[item] = qty
        self.status.config(text="Bill ready")
        self.write(make_bill(quantities, self.student.get()))

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, "end")
            entry.insert(0, "0")
        self.student.set(False)
        self.status.config(text="")
        self.write("")

root = tk.Tk()
root.title("Canteen bill")
app = CanteenApp(root)
root.mainloop()
```

A student orders 2 veg momo, 1 chowmein and 3 milk tea. After "Total":

```text
+- Canteen bill -------------------+
|     Veg momo (Rs 150)  |2____|   |
|     Chowmein (Rs 120)  |1____|   |
|     Milk tea (Rs 35)   |3____|   |
|      [x] Student (10% off)       |
|            [ Total ]             |
|            [ Clear ]             |
|            Bill ready            |
| |Veg momo       2      300.00  | |
| |Chowmein       1      120.00  | |
| |Milk tea       3      105.00  | |
| |Discount 10%          -52.50  | |
| |Total Rs              472.50  | |
| |                              | |
+----------------------------------+
```

If the chowmein box holds `one`, the bill is emptied and the status label says `Chowmein: type a whole number`.

Check the bill: 300 + 120 + 105 = 525; 10% is 52.50; 525 − 52.50 = 472.50.

1. **The loop in `__init__`** makes a label and an entry for each item. To sell thukpa, add it to `MENU`.
2. **`self.entries`** is a dict from item name to its entry, so `show_bill` knows which box has the mistake.
3. **`write()`** switches the box to normal, replaces the text and switches it back (topic 5.7). The columns line up because `Text` uses a font in which every letter has the same width.

::: keyidea
A check button stores its answer in a control variable; read it with `get()`. In a larger app, keep widgets and handlers in a class and the calculation in a separate function.
:::

::: check
1. Why does `extras.py` need two variables and not one shared by both check buttons?
2. In `canteen_app.py`, why does `show_bill()` call `self.write("")` before it checks the quantities?
3. What would the user see in the bill box if `write()` did not set the state to `"normal"` first?
:::

## Connections
Classes hold the app together (Unit 2), and `try`/`except` protects it from bad input (Unit 3). Giving a function to other code, seen with `sorted(key=...)` in Python I and the dict of functions in Unit 2, became the handler. Containers like those of Unit 4 hold the data behind a window.

The canteen app forgets every bill when it closes. Unit 6 (SQL database access) stores such data permanently. In Unit 7 (network programming) programs also wait, this time for messages from other computers. Unit 8 (threads) is about doing a long job without stopping everything else, the problem behind a frozen window.

## Summary
- A GUI program is event-driven: it builds a window, then `mainloop()` waits for events and calls handlers.
- A widget is a visible part, an event is something that happens, and a handler is the function that answers it.
- `command=` passes no argument; `bind()` passes an event object. `event=None` lets one handler serve both.
- Create the root once with `tk.Tk()`. Use `pack()` or `grid()` inside one parent, never both; frames let you combine them.
- Write `command=f`, not `command=f()`. `pack()` and `grid()` return `None`.
- `Entry.get()` always returns a string: call it in a handler, and convert it inside `try`/`except`.
- A `Text` index is `"line.column"`; `get("1.0", "end-1c")` reads everything without the extra newline.
- A check button needs a `BooleanVar` or `IntVar`; read it with `get()`.

## Key terms
| Term | Meaning |
|---|---|
| GUI | a way to use a program through windows, buttons and boxes |
| Tkinter / Tk | Python's standard GUI module / the toolkit it uses |
| Event | something that happens while the program runs, such as a click |
| Event-driven programming | a style in which events decide which function runs |
| Event loop | the loop that waits for events and calls handlers; started by `mainloop()` |
| Widget (component) | one visible part of a window |
| Parent | the window or widget that contains a widget |
| Handler (callback) | a function the event loop calls when an event happens |
| Event object | the object with event details that `bind()` passes to a handler |
| Root window | the main window, made once by `tk.Tk()` |
| Geometry manager | decides the place and size of widgets: `pack()`, `grid()` |
| Frame | an empty container widget |
| Entry / Text | a box for one line / many lines of typing |
| Validation | checking that input is sensible before using it |
| Text index | a position `"line.column"`; lines from 1, columns from 0 |
| Check button | a tick box that is on or off |
| Control variable | an object such as `BooleanVar` that shares its value with a widget |

## Practice questions

### Short answer
**Q1.** Define event-driven programming. Give two examples of events. *[2 marks · Remember]*

**Q2.** Differentiate between `command=` and `bind()`. *[2 marks · Understand]*

**Q3.** What is the purpose of `mainloop()`? What happens to a script if it is left out? *[2 marks · Understand]*

**Q4.** Two entries `a` and `b` contain `4` and `5`. What does `a.get() + b.get()` give? Write the expression that gives their sum. *[2 marks · Apply]*

**Q5.** What do the indexes `"1.0"` and `"end-1c"` mean in a `Text` widget? *[2 marks · Understand]*

**Q6.** `ok = tk.Button(root, text="OK").pack()` runs without error, but `ok.config(text="Yes")` fails. Explain and correct it. *[2 marks · Analyse]*

**Q7.** Write the statements that create a check button "Hostel student" linked to a `BooleanVar`, and an `if` that prints `Hostel` when it is ticked. *[2 marks · Apply]*

### Medium answer
**Q8.** Compare the `pack()` and `grid()` geometry managers. Why must they not be mixed in one parent, and how can one window use both? *[5 marks · Understand]*

**Q9.** Write a Tkinter program that converts a temperature typed in Celsius to Fahrenheit (F = C × 9 / 5 + 32). Show a message if the input is not a number. *[5 marks · Apply]* *(links Unit 3)*

**Q10.** Explain how to insert, read and delete text in a `Text` widget, with an example and output of each. How do you make it read-only? *[5 marks · Apply]*

**Q11.** Explain the working of the event loop with a diagram. *[5 marks · Understand]*

### Long answer
**Q12.** Describe the Button, Entry, Text and Checkbutton widgets with their main options and methods. Write a program that uses all four to build a student's introduction. *[10 marks · Apply]*

**Q13.** Design a hostel mess bill calculator as a class. The user types the days eaten (1 to 31). The rate is Rs 150 per day, or Rs 130 if a "Vegetarian" check button is ticked. Validate the input, show the bill, and explain your design. *[10 marks · Create]* *(links Unit 2)*

### Application
**Q14.** A classmate wrote this tea counter for the canteen at Rs 35 a cup. It does not work. *[10 marks · Evaluate]*

```python
# tea_buggy.py - a tea counter with several mistakes
import tkinter as tk

def show():
    total = entry.get() * 35
    result.config(text="Rs " + total)

root = tk.Tk()
entry = tk.Entry(root).pack()
tk.Button(root, text="Total", command=show()).pack()
result = tk.Label(root, text="").pack()
root.mainloop
```

(a) Find every mistake and explain its effect. (b) Write a corrected program that also handles wrong input. (c) The canteen now wants to sell coffee too. Judge whether you would keep this design or write a class, and give reasons.

## Answers

### Before you start
1. `hi` is the function itself, which you can store or pass to other code. `hi()` calls it, so `Hi` is printed.
2. A ValueError. Put the conversion inside `try:` and handle the error in `except ValueError:`.
3. `self.count` is an attribute of the object, so every method can use it and it lasts as long as the object. `count` would be a local variable that disappears when `__init__` ends.

### 5.1 Introduction
1. `input()` stops the whole program until a line is typed in the console. While it waits, the event loop cannot run, so the window cannot react. `input()` also fixes the order, but in a GUI the user chooses it.
2. Nothing is run; the loop goes back to waiting for the next event.
3. `on_click()` would run at once, while the dict is being made, and print `  handler: add one momo` before the first event. Its result, `None`, would be stored, so the `"click"` event would then fail: `None()` is a TypeError.

**Your turn:**

```python
# tiny_loop2.py - with a handler for "move"
def on_click():
    print("  handler: add one momo")

def on_move():
    print("  handler: show a tip")

handlers = {"click": on_click, "move": on_move}
for event in ["move", "click", "close"]:
    print("Event:", event)
    if event == "close":
        break
    if event in handlers:
        handlers[event]()
print("Loop ended")
```

```text
Event: move
  handler: show a tip
Event: click
  handler: add one momo
Event: close
Loop ended
```

The order of the output follows the events, not the order of the functions in the file.

### 5.2 Components and Events
1. `box` is the widget, `"<Return>"` (the Enter key is pressed) is the event, and `save` is the handler.
2. `"<Enter>"` means that the mouse pointer moves onto the widget. The handler would run when the mouse passes over it, and pressing the Enter key would do nothing. Use `"<Return>"`.
3. `bind("<Double-Button-1>", handler)`. A label has no `command` option, and `command=` cannot describe a double click.

**Your turn:**

```python
# events2.py - one handler for command= and bind()
import tkinter as tk

def add(event=None):
    print("One plate added")

root = tk.Tk()
root.title("Events")
label = tk.Label(root, text="Veg momo Rs 150")
label.pack()
label.bind("<Button-1>", add)
button = tk.Button(root, text="Add", command=add)
button.pack()
root.mainloop()
```

Clicking the label and then pressing the button prints:

```text
One plate added
One plate added
```

`command=` calls `add()`, so `event` is `None`; `bind()` calls `add(event_object)`.

### 5.3 An Example GUI
1. Step 5, placing it. A widget that has not been given to `pack()` or `grid()` exists, but is never shown.
2. `mainloop()` is between the two prints. The program stays inside it, handling events, until the window is closed. Only then does the next line run.
3. The window freezes: it is not redrawn and other buttons do not react, because the event loop cannot continue until the handler returns.

**Your turn:**

```python
# namaste2.py - with a Reset button
import tkinter as tk

def greet():
    message.config(text="Namaste, class!")

def reset():
    message.config(text="Press the button")

root = tk.Tk()
root.title("First GUI")
message = tk.Label(root, text="Press the button")
message.pack()
tk.Button(root, text="Say namaste", command=greet).pack()
tk.Button(root, text="Reset", command=reset).pack()
root.mainloop()
```

```text
+- First GUI -----------+
|   Press the button    |
|    [ Say namaste ]    |
|       [ Reset ]       |
+-----------------------+
```

### 5.4 The root Component
1. The rule is about widgets with the *same parent*. The parent of `form` is `root`, where everything is packed. The parent of the labels is `form`, where everything uses `grid()`.
2. `grid()`. The keys form a table of rows and columns, so each key needs only a row and a column number.
3. It closes the window and ends the event loop, so the program continues with the line after `mainloop()`.

**Your turn:**

```python
# login.py - a login form with grid only
import tkinter as tk

root = tk.Tk()
root.title("Login")
tk.Label(root, text="Username").grid(row=0, column=0)
tk.Entry(root).grid(row=0, column=1)
tk.Label(root, text="Password").grid(row=1, column=0)
tk.Entry(root, show="*").grid(row=1, column=1)
tk.Button(root, text="Login").grid(row=2, column=0, columnspan=2)
root.mainloop()
```

```text
+- Login ---------------------+
|  Username  |______________| |
|  Password  |______________| |
|          [ Login ]          |
+-----------------------------+
```

`show="*"` (topic 5.6) hides the password; it is not required here.

### 5.5 Adding a Button
1. The brackets call `self.add()` while the button is being created, so the count becomes 1 at once. The method returns `None`, and `None` is stored as the command, so pressing the button runs nothing.
2. The lambda is a function that calls `add_plates(5)` later, at each press. Without `lambda`, `add_plates(5)` is called once, immediately, and its result is stored as the command.
3. The handler would create a new local `count`, equal to 0, at every press and then add 1. It would show 1 each time. The count must be kept outside the handler, for example in `self.count`.

**Your turn:**

```python
# counter2.py - one method and three buttons
import tkinter as tk

class PlateCounter:
    def __init__(self, root):
        self.count = 0
        self.label = tk.Label(root, text="Plates: 0")
        self.label.pack()
        tk.Button(root, text="-1", command=lambda: self.change(-1)).pack(side="left")
        tk.Button(root, text="+1", command=lambda: self.change(1)).pack(side="left")
        tk.Button(root, text="+5", command=lambda: self.change(5)).pack(side="left")

    def change(self, n):
        self.count = max(0, self.count + n)
        self.label.config(text=f"Plates: {self.count}")

root = tk.Tk()
root.title("Counter")
app = PlateCounter(root)
root.mainloop()
```

After pressing `+5`, `+1` and `-1`:

```text
+- Counter ------------+
|      Plates: 5       |
| [ -1 ] [ +1 ] [ +5 ] |
+----------------------+
```

### 5.6 Entry Widgets
1. Zero and all negative whole numbers, such as `0` and `-4`. `int()` converts them without an error, so the program would show `Cost: Rs 0` or a negative cost.
2. `entry.delete(0, "end")` and then `entry.insert(0, "1")`.
3. In the console. An error inside a handler does not close the window; Tkinter prints `Exception in Tkinter callback` and the traceback there. (If there is no traceback, check for `command=f()`.)

**Your turn:**

```python
# average.py - the average of two marks
import tkinter as tk

def average():
    try:
        python = float(python_box.get())
        maths = float(maths_box.get())
    except ValueError:
        result.config(text="Type numbers only")
        return
    result.config(text=f"Average: {(python + maths) / 2:.2f}")

root = tk.Tk()
root.title("Marks")
tk.Label(root, text="Python").pack()
python_box = tk.Entry(root, width=10)
python_box.pack()
tk.Label(root, text="Maths").pack()
maths_box = tk.Entry(root, width=10)
maths_box.pack()
tk.Button(root, text="Average", command=average).pack()
result = tk.Label(root, text="")
result.pack()
root.mainloop()
```

```text
+- Marks ---------------+
|        Python         |
|     |78________|      |
|         Maths         |
|     |65________|      |
|      [ Average ]      |
|    Average: 71.50     |
+-----------------------+
```

(78 + 65) / 2 = 71.5. To be stricter, you could also reject marks below 0 or above 100 with an `if`.

### 5.7 Text Widgets
1. `'Pok'`: columns 0, 1 and 2 of line 1. Column 3 is not included.
2. The widget always keeps one newline of its own at the end, and `"end"` includes it. `get("1.0", "end-1c")` would give an empty string.
3. The widget is probably `state="disabled"`, so `insert()` is ignored. Call `bill.config(state="normal")`, insert, then set it back to `"disabled"`.

**Your turn:**

```python
# sign.py - add a line at the end of a Text widget
import tkinter as tk

def sign():
    box.insert("end", "\n- A student")

root = tk.Tk()
root.title("Feedback")
box = tk.Text(root, width=30, height=4)
box.pack()
tk.Button(root, text="Sign", command=sign).pack()
root.mainloop()
```

```text
+- Feedback -----------------------+
| |Momo is cold.                 | |
| |- A student                   | |
| |                              | |
| |                              | |
|             [ Sign ]             |
+----------------------------------+
```

### 5.8 Check buttons
1. The two answers are independent. With one shared variable, ticking one box would tick the other too, and the program could not tell "student only" from "box only".
2. So that an old bill never stays on the screen next to an error message. Otherwise the cashier could charge the previous customer's total.
3. Nothing: the box would stay empty. While it is disabled, `delete()` and `insert()` are ignored without an error.

**Your turn:**

```python
# password.py - show or hide a password
import tkinter as tk

def update_show():
    entry.config(show="" if visible.get() else "*")

root = tk.Tk()
root.title("Password")
entry = tk.Entry(root, show="*")
entry.pack()
visible = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Show password", variable=visible,
               command=update_show).pack()
root.mainloop()
```

When the user has typed `momo123` and ticked the box:

```text
+- Password --------------+
|    |momo123________|    |
|    [x] Show password    |
+-------------------------+
```

### Practice questions
**Q1.** Event-driven programming is a style in which the program waits for events and runs a chosen function (handler) when each one happens, so the user decides the order. Examples of events: a mouse click on a button and a key press.

**Q2.** `command=` is an option of buttons, check buttons and a few other widgets; it reacts to the widget's main action and calls the handler with no argument. `bind()` is a method of every widget; it can react to any event, such as `"<Return>"`, and passes an event object to the handler.

**Q3.** `mainloop()` starts the event loop, which waits for events and calls the handlers until the window is closed. Without it, a script reaches its last line and ends at once, so the window disappears before it can be seen or used.

**Q4.** It gives the string `'45'`, because `get()` returns strings and `+` joins them. The sum is `int(a.get()) + int(b.get())`, which gives 9.

**Q5.** `"1.0"` is line 1, column 0: the first character. `"end-1c"` is one character before the end, so the newline that the widget always adds is left out. `box.get("1.0", "end-1c")` returns exactly the text in the box.

**Q6.** `pack()` returns `None`, so `ok` is `None`, not a button, and `ok.config(...)` raises an AttributeError. Correct: `ok = tk.Button(root, text="OK")`, then `ok.pack()` on the next line.

**Q7.**

```python
hostel = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Hostel student", variable=hostel).pack()
# later, inside a handler:
if hostel.get():
    print("Hostel")
```

**Q8.** Marking points:

- What a geometry manager does (½ mark).
- `pack()`: places along a side, with `side`, `fill`, `padx`, `pady`; example (1 mark).
- `grid()`: rows and columns, with `row`, `column`, `sticky`, `columnspan`; example (1 mark).
- When to use each (1 mark).
- Why not mixed, with the TclError (1 mark); frames as the solution (½ mark).

Model answer: A geometry manager decides the place and size of widgets inside their parent. A widget that is not given to one is never shown.

`pack()` places widgets one after another along a side of the parent. The default side is the top, so packed widgets form a column; `side="left"` makes a row. `fill="x"` stretches a widget across the width, and `padx` and `pady` add space outside it. Example: `button.pack(side="left", padx=5)`. It is short to write and best for a few widgets in a line.

`grid()` treats the parent as a table. Each widget gets a `row` and a `column`, both counted from 0. `sticky="w"` holds it to the left side of its cell, and `columnspan=2` lets it cover two columns. Example: `entry.grid(row=0, column=1)`. It is best for forms, where labels and boxes must line up.

The two must not be used for widgets with the same parent, because each manager wants to control the whole parent. If `root` already has a packed label, then `tk.Entry(root).grid(row=0, column=0)` raises a TclError.

To use both in one window, group the widgets in frames. For example, a frame `form` contains labels and entries placed with `grid()`, a frame `bar` contains buttons placed with `pack()`, and both frames are packed in `root`. Every parent then has only one manager, so the rule is kept.

**Q9.** Marking points: window, label, entry and button created and placed (1 mark); handler connected without brackets (1 mark); `float(entry.get())` (1 mark); `try`/`except ValueError` with a message in the window (1 mark); correct formula, output and `mainloop()` (1 mark).

```python
# celsius.py - convert Celsius to Fahrenheit
import tkinter as tk

def convert():
    try:
        c = float(entry.get())
    except ValueError:
        result.config(text="Type a number, like 25")
        return
    result.config(text=f"{c:.1f} C = {c * 9 / 5 + 32:.1f} F")

root = tk.Tk()
root.title("Temperature")
tk.Label(root, text="Celsius:").pack()
entry = tk.Entry(root, width=10)
entry.pack()
tk.Button(root, text="Convert", command=convert).pack()
result = tk.Label(root, text="")
result.pack()
root.mainloop()
```

```text
+- Temperature ---------+
|       Celsius:        |
|     |25________|      |
|      [ Convert ]      |
|    25.0 C = 77.0 F    |
+-----------------------+
```

The text is read inside the handler, because it exists only after the user has typed. `get()` returns a string, so `float()` converts it; `float` is used instead of `int` because a temperature may be 36.6. Letters or an empty box raise a ValueError. The `except` part shows a message in the window and returns, so the program continues and the user can try again. For 25, the result is 25 × 9 / 5 + 32 = 77.

**Q10.** Marking points: the index `"line.column"`, lines from 1 and columns from 0 (1 mark); `insert()`, `get()` and `delete()` with an example and output (1 mark each); read-only with `state="disabled"` and how to update it (1 mark).

Model answer: A `Text` widget holds many lines, so a position is written as the string `"line.column"`. Lines are counted from 1 and columns from 0, so `"1.0"` is the first character. `"end"` is the position after the last newline, and `"end-1c"` is one character before it.

```python
>>> import tkinter as tk
>>> root = tk.Tk()
>>> box = tk.Text(root)
>>> box.insert("1.0", "Namaste\nKathmandu")
>>> box.insert("end", "!")
>>> box.get("1.0", "end-1c")
'Namaste\nKathmandu!'
>>> box.get("2.0", "2.3")
'Kat'
>>> box.delete("1.0", "2.0")
>>> box.get("1.0", "end-1c")
'Kathmandu!'
```

`insert(index, text)` puts the text in at the index. `get(first, last)` returns the characters from `first` up to, but not including, `last`. `"end-1c"` is used to read everything, because the widget always keeps one extra newline at the end. `delete(first, last)` removes the same kind of range; here `"1.0"` to `"2.0"` is the whole first line with its newline. `box.delete("1.0", "end")` empties the box.

To make the widget read-only, use `box.config(state="disabled")`. The user can then not type in it. The program's own `insert()` and `delete()` are also ignored, without an error. So to change the text, set the state to `"normal"`, insert or delete, and then set it back to `"disabled"`. This is useful for output such as a bill.

**Q11.** Marking points: definition of event loop and event (1 mark); started by `mainloop()`, ends when the window closes (1 mark); the cycle wait, find handler, run, wait again (1 mark); diagram (1 mark); handlers must be short, or the window freezes (1 mark).

Model answer: An event is something that happens while the program runs, such as a click, a key press or the closing of a window. The event loop is a loop inside Tkinter that waits for events and calls the functions connected to them. It starts when the program calls `root.mainloop()`.

The loop repeats the same steps. It waits for the next event. If the window has been closed, the loop ends, and the program continues with the line after `mainloop()`. Otherwise it checks whether a handler is connected to that event, with `command=` or `bind()`. If there is one, the loop calls it; if not, the event is ignored. Then it waits again.

Diagram (as in Figure 5.2): Wait for event → Window closed? → (yes) loop ends; (no) → Function connected? → (yes) run the function → back to wait; (no) → back to wait.

For example, with `tk.Button(root, text="Say namaste", command=greet)`, pressing the button is an event. The loop calls `greet()`, which changes the text of a label, and returns. The loop then redraws the window and waits again.

Because there is only one loop, it can do only one thing at a time. While a handler is running, no other event is handled and the screen is not redrawn. A handler with `time.sleep(10)` therefore freezes the window for ten seconds. Handlers should be short.

**Q12.** Marking points:

- Button: `text`, `command`, `state`; command without brackets (1½ marks).
- Entry: one line; `get()` (a string), `insert()`, `delete()` (1½ marks).
- Text: many lines; `"line.column"`; `get("1.0", "end-1c")`, `insert()`, `delete()` (1½ marks).
- Checkbutton: `variable=` with `BooleanVar` or `IntVar`, `get()`, `set()` (1½ marks).
- Program: all four created and placed (1 mark), handler correct (2 marks), output shown (1 mark).

Model answer: A **Button** is a widget that the user presses to run a handler. Its `text` option gives the words on it, and `command` gives the handler. The handler must be written without brackets, `command=build`, because `build()` would call it immediately. `state="disabled"` switches the button off, and `config()` changes any option later.

An **Entry** is a box for one line of text. `get()` returns the text, always as a string, so numbers must be converted with `int()` or `float()` inside `try`/`except`. `insert(0, "Ram")` puts text at the start, and `delete(0, "end")` empties the box. The option `show="*"` hides a password. The entry should be read inside a handler, after the user has typed.

A **Text** is a box for many lines. A position is the string `"line.column"`, with lines counted from 1 and columns from 0. `insert("1.0", text)` inserts at the start, `get("1.0", "end-1c")` reads everything without the extra newline that the widget keeps at the end, and `delete("1.0", "end")` clears it. With `state="disabled"` the text is read-only.

A **Checkbutton** is a tick box for a yes/no answer. It is linked to a control variable with `variable=`. A `BooleanVar` gives True or False, and an `IntVar` gives 1 or 0. The program reads it with `get()` and changes it with `set()`. Several check buttons need one variable each.

```python
# intro.py - build a student's introduction
import tkinter as tk

def build():
    name = name_box.get().strip()
    if name == "":
        output.delete("1.0", "end")
        output.insert("1.0", "Please type your name.")
        return
    lines = [f"My name is {name}."]
    if hostel.get():
        lines.append("I live in the hostel.")
    output.delete("1.0", "end")
    output.insert("1.0", "\n".join(lines))

root = tk.Tk()
root.title("Introduction")
tk.Label(root, text="Name:").pack()
name_box = tk.Entry(root, width=20)
name_box.pack()
hostel = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Hostel student", variable=hostel).pack()
tk.Button(root, text="Build", command=build).pack()
output = tk.Text(root, width=26, height=2)
output.pack()
root.mainloop()
```

```text
+- Introduction ---------------+
|            Name:             |
|    |Sita Sharma_________|    |
|      [x] Hostel student      |
|          [ Build ]           |
| |My name is Sita Sharma.   | |
| |I live in the hostel.     | |
+------------------------------+
```

When "Build" is pressed, the event loop calls `build()`. The handler reads the entry and removes extra spaces. An empty name gives a message instead of a wrong sentence. The check button decides whether the second line is added. The old text is deleted before the new text is inserted, so pressing the button twice does not show the introduction twice.

**Q13.** Marking points:

- Class with widgets and data as attributes, handlers as methods (2 marks).
- Entry, Checkbutton with `BooleanVar`, Button and result label created and placed (2 marks).
- Validation: ValueError and the range 1 to 31, each with a message (2 marks).
- Correct rate and bill (1 mark); root, object and `mainloop()` (1 mark).
- Explanation of the design (2 marks).

Model answer:

```python
# mess_app.py - hostel mess bill calculator
import tkinter as tk

def mess_bill(days, vegetarian):
    rate = 130 if vegetarian else 150
    return days * rate

class MessApp:
    def __init__(self, root):
        tk.Label(root, text="Days eaten (1-31):").pack()
        self.days = tk.Entry(root, width=10)
        self.days.pack()
        self.days.bind("<Return>", self.calculate)
        self.veg = tk.BooleanVar(value=False)
        tk.Checkbutton(root, text="Vegetarian", variable=self.veg).pack()
        tk.Button(root, text="Show bill", command=self.calculate).pack()
        self.result = tk.Label(root, text="")
        self.result.pack()

    def calculate(self, event=None):
        try:
            days = int(self.days.get())
        except ValueError:
            self.result.config(text="Type a whole number")
            return
        if days < 1 or days > 31:
            self.result.config(text="Days must be 1 to 31")
            return
        amount = mess_bill(days, self.veg.get())
        self.result.config(text=f"Bill: Rs {amount:,.2f}")

root = tk.Tk()
root.title("Mess bill")
app = MessApp(root)
root.mainloop()
```

```text
+- Mess bill -----------+
|  Days eaten (1-31):   |
|     |28________|      |
|    [x] Vegetarian     |
|     [ Show bill ]     |
|   Bill: Rs 3,640.00   |
+-----------------------+
```

Check: 28 × 130 = 3,640. Without the tick, it is 28 × 150 = 4,200.

*The class.* The handler needs the entry, the variable and the result label. In a class they are attributes (`self.days`, `self.veg`, `self.result`), so every method can use them and no global names are needed. `__init__` builds the window once; `calculate` is the handler. Labels and buttons that are never used again are not stored.

*The calculation.* `mess_bill()` is a separate function that does not use any widget. It can be tested alone, for example `mess_bill(28, True)` gives 3640, and the rates are in one place if they change.

*The events.* The button is connected with `command=self.calculate`, without brackets. The Enter key is connected with `bind("<Return>", ...)`. `bind()` passes an event object and `command=` does not, so the method has the parameter `event=None` and serves both.

*The validation.* `get()` returns a string, so it is converted with `int()` inside `try`. Letters, an empty box or `2.5` raise a ValueError, and the user sees "Type a whole number". Then an `if` checks the range, because 0, -3 and 40 are valid integers but impossible days. In both cases the method returns before calculating. Every press gives the user a bill or a message, and the old result is always replaced, so a wrong bill never stays on the screen.

**Q14.** Marking points:

- (a) Five mistakes with their effects (5 marks): `pack()` result stored for `entry` and for `result`; `command=show()`; text multiplied as a string; joining without validation; `mainloop` without brackets.
- (b) Corrected program with validation and correct output (3 marks).
- (c) A judgement with at least two reasons (2 marks).

Model answer: (a)

1. `entry = tk.Entry(root).pack()` stores `None`, because `pack()` returns `None`. `entry.get()` then raises an AttributeError. `result` has the same mistake.
2. `command=show()` calls `show()` while the button is being created. At that moment `entry` is `None`, so the program stops at once with `AttributeError: 'NoneType' object has no attribute 'get'`. This is the first error you see. It should be `command=show`.
3. `entry.get()` returns a string, so `entry.get() * 35` repeats the text: `"3"` becomes a row of 35 threes, not 105. It needs `int(entry.get())`.
4. After that correction `total` is a number, so `"Rs " + total` raises a TypeError. Use an f-string. Also, nothing handles wrong input: `three` or an empty box would raise a ValueError that the user never sees.
5. `root.mainloop` has no brackets, so the event loop never starts and the script ends at once.

(b)

```python
# tea_fixed.py - the corrected tea counter
import tkinter as tk

def show():
    try:
        cups = int(entry.get())
    except ValueError:
        result.config(text="Type a whole number")
        return
    if cups < 1:
        result.config(text="At least 1 cup")
        return
    result.config(text=f"Rs {cups * 35}")

root = tk.Tk()
root.title("Tea")
entry = tk.Entry(root, width=10)
entry.pack()
tk.Button(root, text="Total", command=show).pack()
result = tk.Label(root, text="")
result.pack()
root.mainloop()
```

```text
+- Tea -----------------+
|     |3_________|      |
|       [ Total ]       |
|        Rs 105         |
+-----------------------+
```

(c) For one drink, a function and a few global names are short and clear, so this design is acceptable. With coffee added, I would write a class with a price dictionary, as in `canteen_app.py`. First, a loop over the dictionary makes a label and an entry for each drink, so no code is copied. Second, the entries are kept in one attribute, so the handler can check them all and name the box that is wrong. Third, a new drink or a new price changes only the dictionary. The cost is a slightly longer program, which is worth it as soon as there is more than one item.

## Further reading
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a short reference to the `tkinter` module and its widgets.
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the parts on classes and on functions as objects, the two ideas behind handlers and class-based windows.
- The official documentation at docs.python.org: Library Reference, "Graphical User Interfaces with Tk" and "tkinter — Python interface to Tcl/Tk"; for classes and exceptions, the Tutorial.
