# Unit 5: Writing GUIs in Python (Tkinter) — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 5.1 The event loop | 25 min | Medium | the user, not the file, decides the order | Add `on_move()` to `tiny_loop.py` |
| 5.2 Widgets, events and handlers | 35 min | Medium | `command=` passes nothing, `bind()` passes one argument | One handler for a button and a label |
| 5.3 A first complete GUI | 30 min | Easy | a missing `mainloop()`; a slow handler freezes the window | Add a Reset button |
| 5.4 The root window and layout | 30 min | Medium | mixing `pack()` and `grid()` in one parent | Login window with `grid()` |
| 5.5 Buttons | 37 min | Hard | `command=f()`; storing the result of `pack()` | Counter with `change(n)` and `lambda` |
| 5.6 Entry widgets | 38 min | Hard | reading before the user types; `get()` gives a string | Average of two marks |
| 5.7 Text widgets | 20 min | Medium | the `"line.column"` index; `"end-1c"` | Practice Q10 |
| 5.8a Check buttons | 25 min | Medium | `if student:` instead of `student.get()` | Practice Q12 |
| 5.8b The canteen bill app | 60 min | Hard | keeping the calculation apart from the widgets | Hostel gate pass |

**Needs from before:** functions, `lambda` and dictionaries (Python I); classes and `self` (Unit 2); `try`/`except` and ValueError (Unit 3); format specifications like `,.2f` (Unit 1). **Sets up:** Unit 6 (storing the app's data), Unit 7 (programs that wait for messages), Unit 8 (threads, the cure for a frozen window).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1 The event loop

*25 min · Session 1 · Medium*

::: keyidea
A GUI program sets up its window, then waits in an **event loop**; each event runs the function connected to it. The user decides the order, not the file.
:::

**Open with.** Retrieval: "`hi` or `hi()`?" (the function; a call). Then the cashier wants to press anything, in any order. Play the *human event loop*: one student is the loop, three hold cards `on_click`, `on_key`, `on_close`. The class calls events in any order; the loop points to the right card. Call "mouse moves": nobody has that card, so nothing happens. Then draw Figure 5.2. Everyone runs `py -m tkinter`: a test window with a QUIT button should open.

**Board example.** `tiny_loop.py`: `handlers = {"click": on_click, "key": on_key}`, then a loop over `["click", "move", "key", "close"]`. Click and key run their handler, `move` is ignored, `close` breaks, then `Loop ended`. No brackets in the dict, so nothing runs yet.

**Ask the class.**

1. "Why can a GUI program not just call `input()` for each value?" → **`input()` stops everything, so the event loop cannot run; it also fixes the order**. A blank look means they still think the program decides the order.
2. "In Figure 5.2 the mouse moves, but no function is connected. What happens?" → **nothing; the loop goes back to waiting**. "An error" means they think every event needs a handler.
3. "The dict holds `on_click()` instead of `on_click`. What changes?" → **it runs at once while the dict is made, `None` is stored, and the click later fails with a TypeError**. A wrong answer here predicts Trap 1 in 5.5.

::: misconception
"The functions run in the order I wrote them." The file only *connects* functions to events. In the human loop, ask one handler to count slowly to 20 while the class calls events: that is a frozen window.
:::

**Check before moving on.** "Who decides the order in a console program, and in a GUI?" (the program; the user)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** "Your turn" in 5.1: add `on_move()` printing `  handler: show a tip`, use the events `["move", "click", "close"]`, give the output. *Rubric: function written (1), added to `handlers` without brackets (1), output in event order (2).*
- **Stretch:** Practice Q11: explain the event loop with a diagram.

**Use.** Notes 5.1, Figure 5.2 · Interactive: Events, handlers and the event loop · Exam: Q1, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2 Widgets, events and handlers

*35 min · Session 1 · Medium*

::: keyidea
A widget is what the user sees, an event is what the user does, and a handler is your function that joins the two. `command=` passes **no** argument; `bind()` passes **one**, the event object.
:::

**Open with.** Keep the language tip on the board all unit: *Widget = a thing you see. Event = something that happens. Handler = the function that answers. Parent = the box that contains it.*

**Board example.** `events.py`: a label with `label.bind("<Button-1>", clicked)`, where `def clicked(event)` prints `event.x` and `event.y`; a button with `command=add`, where `def add()` takes nothing. Click the label, then the button: `Label clicked at x = 12 y = 5`, then `Button pressed` (coordinates depend on where you click). Then the `command=` / `bind()` table. Then the interactive page: tick "add() is slow", press Add and click the label twice; students predict first.

**Ask the class.**

1. "In `box.bind("<Return>", save)`, which is the widget, the event, the handler?" → **`box`, `"<Return>"`, `save`**. Mixing them up means the language tip needs another round.
2. "You want the Enter key. What goes wrong with `"<Enter>"`?" → **it means the mouse pointer moves onto the widget, so pressing Enter does nothing; use `"<Return>"`**.
3. "`command=` or `bind()` for a double click on a label?" → **`bind("<Double-Button-1>", ...)`**. A label has no `command` option, and `command=` cannot describe a double click.

::: misconception
"A handler for `bind()` is the same as one for `command=`." Bind `add()` from `events.py` and each click gives `TypeError: add() takes 0 positional arguments but 1 was given`. Fix it once with a default: `def add(event=None):` serves both.
:::

**Check before moving on.** "How many arguments does a handler get from `command=`, and from `bind()`? Which event string is the Enter key?" (none; one; `"<Return>"`)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** "Your turn" in 5.2: one handler `add` for the button's `command=` and a click on the label. *Rubric: `event=None` default (2), connected in both places without brackets (2), both actions print (1).*
- **Stretch:** Bind `"<Double-Button-1>"` on the label to a second handler, and explain in two sentences why `command=` could not do this.

**Use.** Notes 5.2, Figure 5.3, `command=` / `bind()` table · Interactive: Events, handlers and the event loop · Exam: Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3 A first complete GUI

*30 min · Session 2 · Easy*

::: keyidea
Import, define handlers, create the root, create widgets, place them, call `mainloop()`: every Tkinter program has these **six steps**.
:::

**Open with.** Retrieval: 5.2 "Check yourself" question 1. Then type `namaste.py` together, one step at a time, with the step number as a comment.

**Board example.** `namaste.py`: `greet()` runs `message.config(text="Namaste, class!")` and prints `greet() ran`. `Before mainloop()` is printed before `root.mainloop()`, `Window closed` after it. Students predict the console: `Before mainloop()`, `greet() ran`, `Window closed`. Show Figure 5.4. Then remove `root.mainloop()` and run from Command Prompt: no window. Then the `freeze.py` demo from the teacher guide: press "Slow job", then "Say hi". `hi` waits five seconds and `Working...` never appears, because the screen is redrawn only while the loop waits. Try it once before class.

**Ask the class.**

1. "A button was created, but it does not appear, and there is no error. Which step was forgotten?" → **step 5, placing it with `pack()` or `grid()`**. Students who blame Tkinter have not learned the six steps yet.
2. "Why is `Window closed` not printed straight after `Before mainloop()`?" → **the program stays inside `mainloop()` until the window is closed**. "A bug" means they think a file always runs top to bottom without stopping.
3. "A handler contains a loop that takes 30 seconds. What does the user see?" → **a frozen window: not redrawn, other buttons dead**.

::: misconception
"No error and no window, so Tkinter is broken." Usually `root.mainloop()` is missing, or written without brackets. IDLE may keep the window open and hide the mistake, so run programs from Command Prompt (`py namaste.py`) with the console beside the window.
:::

**Check before moving on.** "A label is created but never appears. Which step is missing?" (placing it with `pack()` or `grid()`)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** "Your turn" in 5.3: a "Reset" button that puts back `Press the button`. *Rubric: `reset()` with one `config()` call (2), button created and packed before `mainloop()` (2), `command=` without brackets (1).*
- **Stretch:** Mark every line of your Reset version with its step (1-6), and explain why `greet()` can use `message` although `message` is created later in the file.

**Use.** Notes 5.3, Figure 5.4 · Teacher guide: `freeze.py` · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4 The root window and layout

*30 min · Session 2 · Medium*

::: keyidea
One root window, made once by `tk.Tk()`, holds everything. Inside each parent use **either** `pack()` or `grid()`, never both; frames let you combine them.
:::

**Open with.** A form needs labels on the left, boxes on the right and buttons at the bottom. Students draw the window on squared paper first: things in columns → `grid()`; things in one line → `pack()`. A frame is a tray: arrange things on the tray, then put the whole tray on the table.

**Board example.** Draw `layout.py` as boxes before running it. `root` has two frames, both packed. `form` uses `grid()`: labels "Name" and "Room no." in column 0 with `sticky="w"`, entries in column 1. `bar` packs "Save" and "Close" with `side="left", padx=5`. Run it, then draw Figure 5.5, the component tree. Then cause the TclError on purpose: pack one label and grid one entry in `root`. Read the last line first: `cannot use geometry manager grid inside . which already has slaves managed by pack` (Tk 9.0 words it differently).

**Ask the class.**

1. "In `layout.py`, why may `form` be packed while its labels use `grid()`?" → **the rule is per parent: `root` uses only `pack()`, `form` uses only `grid()`**. A wrong answer means they read the rule as "one manager per window".
2. "Which manager for a calculator's number keys?" → **`grid()`: the keys form rows and columns**.
3. "What does `root.destroy()` do to the event loop?" → **closes the window and ends the loop; the program goes on after `mainloop()`**.

::: misconception
"I can pack the title and grid the rest in the same window." Tk refuses with a TclError. Don't move widgets between managers until it stops complaining: move the grid widgets into their own frame.
:::

**Check before moving on.** "How can one window use both `pack()` and `grid()`?" (put the widgets in different frames)

**Assign.**

- **Easy:** 5.4 "Check yourself" questions 1-3, as homework.
- **Core:** "Your turn" in 5.4: a login window with `grid()` only; the Login button in row 2 across both columns. *Rubric: rows and columns right (2), `columnspan=2` (1), only `grid()` in `root` (1), runs (1).*
- **Stretch:** Practice Q8: compare `pack()` and `grid()`, say why they must not be mixed, and how one window uses both.

**Use.** Notes 5.4, Figure 5.5, `pack()` / `grid()` table · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.5 Buttons

*37 min · Session 3 · Hard (the two traps students meet all unit)*

::: keyidea
Give `command=` the function itself, not a call. Create and place a widget on separate lines if you need it later. Keep data between presses in a class.
:::

**Open with.** Retrieval: 5.4 "Check yourself" question 1. Then: the canteen counts plates; `+` adds one, `-` removes one, never below zero. Where does the count live? A handler's local variables disappear when it ends.

**Board example.** `counter.py`: class `PlateCounter` with `self.count`, a label, a `-` button that starts `state="disabled"`, and `command=self.add`. `refresh()` is the only method that updates the window; it enables `-` only when the count is above 0. Draw Figure 5.6. Then a handler that needs a value: `command=lambda: add_plates(5)`.

**Ask the class.**

1. ConcepTest 1 (vote, pairs, re-vote): `command=hi()`, the user presses "Go" once. → **B: `hi`, then `ready`**. A reads `hi()` as `hi`; C thinks the button still works (its command is `None`); D thinks Python refuses the brackets. Then run `command_trap.py`.
2. "With `command=self.add()` the label shows `Plates: 1` before any press, and the button is dead. Why?" → **the call runs while the button is made, and its result, `None`, is stored as the command**.
3. "Why does `count = 0` inside `add()` never pass 1?" → **a new local `count` is made at every press; keep it in `self.count`**.

::: misconception
Trap 2: `save = tk.Button(root, text="Save").pack()` stores `None`, so `save.config(...)` gives `AttributeError: 'NoneType' object has no attribute 'config'`. Teach the reflex: that error → look for `.pack()` at the end of a line starting `name =`. For Trap 1: `f` is a phone number you give the button; `f()` is calling now and giving it the silence afterwards.
:::

**Check before moving on.** "Correct this when `b` is needed later: `b = tk.Button(root, text="OK", command=save()).pack()`" (`b = tk.Button(root, text="OK", command=save)`, then `b.pack()`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** "Your turn" in 5.5: one method `change(self, n)` using `max(0, self.count + n)`, and buttons `-1`, `+1`, `+5` with `lambda`. *Rubric: `change()` correct (2), one `lambda` per button (2), never below 0 (1).*
- **Stretch:** Add a `refresh()` to your version that disables `-1` at 0, as `counter.py` does.

**Use.** Notes 5.5, Figure 5.6, Traps 1 and 2 · Exam: Q6, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.6 Entry widgets

*38 min · Sessions 3–4 · Hard*

::: keyidea
Read an `Entry` **inside a handler**. `get()` always gives a string: convert it inside `try`/`except`, then check the range with `if`.
:::

**Open with.** The cashier types `3`; someone types `three`, or presses with an empty box. A good program answers all of them and never crashes. At `>>>`: `insert(0, "25")`, `insert("end", "0")`, `get()` → `'250'`; `get() + 1` → TypeError; `int(get()) + 1` → `251`; `delete(0, "end")` empties it.

**Board example.** `plates.py` with Figure 5.7. `show_cost(event=None)` serves the button and `<Return>`. `int(entry.get())` in `try`; ValueError → `Type a whole number, like 3`; below 1 → `Order at least 1 plate`; else `Cost: Rs 1,800` for 12. Students try `12`, `three`, empty, `2.5`, `0`. In Session 4, remove the `try`, type `three`: the console shows `Exception in Tkinter callback` and the window stays open.

**Ask the class.**

1. ConcepTest 2: `name = entry.get()` before `mainloop()`; the user types `Sita` and presses OK. → **B: `Hi ` and no name**. A thinks `name` stays linked to the box; C thinks a handler cannot read a global; D confuses the variable with its name in quotes.
2. "Remove `if plates < 1`. Which inputs are accepted wrongly?" → **0 and negative whole numbers, such as `-4`**. "None" means they think `int()` checks the range.
3. "A button does nothing. Where do you look first?" → **the console: the traceback is there**. No traceback → look for `command=f()`.

::: misconception
`a.get() + b.get()` with 3 and 4 typed gives `'34'`, not 7. Say it as a rule: `get()` is `input()` in a box, so convert before you calculate.
:::

**Check before moving on.** "What type does `entry.get()` return?" (always a string)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** "Your turn" in 5.6 (`average.py`): two entries and an "Average" button; `Average: 71.50` for 78 and 65, or `Type numbers only`. *Rubric: both `float()` calls in one `try` (2), one `except ValueError` with a message (1), right average to 2 places (1), read inside the handler (1).*
- **Stretch:** Practice Q9: Celsius to Fahrenheit, with a message for bad input.

**Use.** Notes 5.6, Figure 5.7, input table · Lab check: run `plates.py` by hand before class (the real Enter key was not tested) · Exam: Q4, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.7 Text widgets

*20 min · Session 4 · Medium*

::: keyidea
A `Text` index is the string `"line.column"`: lines from **1**, columns from **0**. Read everything with `get("1.0", "end-1c")`.
:::

**Open with.** A complaint to the hostel warden needs several lines; an `Entry` has only one. Read `"1.0"` aloud as "line one, column zero", never "one point zero".

**Board example.** Figure 5.8: `"2.5"` → line 2, column 5 → `i` in `Momo is cold.` At `>>>`: insert `"Dear sir,\nMomo is cold."`; `get("2.0", "2.4")` → `'Momo'`; `get("1.0", "end")` ends with an extra `\n`; `"end-1c"` leaves it out; `delete("1.0", "2.0")` leaves `'Momo is cold.'`. Then `feedback.py`: `split()` on all the text counts words on every line, 2 + 3 = 5. If you run late, leave `feedback.py` for home.

**Ask the class.**

1. ConcepTest 3: after `insert("1.0", "momo\ntea")`, what does `get("1.0", "2.1")` return? → **A: `'momo\nt'`**. B thinks the last index is included; C counts columns from 1; D thinks only the line of the second index is read.
2. "Nothing typed, but `len(box.get("1.0", "end"))` is 1. Why?" → **the widget always keeps one newline of its own at the end**.
3. "`bill.insert("1.0", "Total")` shows nothing, with no error. Cause?" → **the box is `state="disabled"`; set `"normal"`, insert, set it back**. Students who say "a bug in Tk" have missed that disabled ignores code too.

::: misconception
"The first character is at `"0.0"`, or at `0`." Tk quietly treats `"0.0"` as `"1.0"`, so it seems to work; the number `0` gives `TclError: bad text index`. It is a string, not a decimal: `"1.10"` is column 10, not column 1.
:::

**Check before moving on.** "Write the call that reads everything typed in the Text widget `box`." (`box.get("1.0", "end-1c")`)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q10: insert, read and delete with an example and output of each; make it read-only. *Rubric: the index (1), `insert()`, `get()`, `delete()` with output (1 each), read-only and how to update it (1).*
- **Stretch:** "Your turn" in 5.7: a "Sign" button that adds `- A student` as a new last line.

**Use.** Notes 5.7, Figure 5.8, Entry vs Text table · Exam: Q5, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.8a Check buttons

*25 min · Session 4 · Medium*

::: keyidea
A check button stores its answer in a **control variable** (`BooleanVar` or `IntVar`). Read it with `get()`: the variable object itself always counts as true.
:::

**Open with.** "Student discount?" "Take-away box?" Two yes/no questions; the customer may want both, one or neither. How does a tick become a value in Python?

**Board example.** Draw Figure 5.9, then `extras.py`: `student` is a `BooleanVar`, `box` an `IntVar`, both check buttons have `command=show`. `show()` starts from 300 every time, multiplies by 0.9 if `student.get()`, then adds `20 * box.get()`. Pairs fill in the four rows of the table before running: Rs 300.00, 270.00, 320.00, 290.00.

**Ask the class.**

1. ConcepTest 4: the box is **not** ticked; the handler tests `if student:`. → **B: `10% off`**. A thinks the object is its value (it needs `student.get()`); C thinks an unticked box stops the handler; D thinks Python cannot test such an object.
2. "Why does `extras.py` need two variables, not one shared?" → **the answers are independent; one variable would tick both boxes**.
3. "Each click takes another 10% off. Why?" → **the handler changes the old total; start again from 300 each time**.

::: misconception
At `>>>`, show `bool(student)` → `True` while `student.get()` → `False`. Then the second mistake: making the variable before `tk.Tk()` gives `RuntimeError: Too early to create variable: no default root window`.
:::

**Check before moving on.** "`veg` is a BooleanVar. Write an `if` line that tests whether its box is ticked." (`if veg.get():`)

**Assign.**

- **Easy:** Practice Q7, on paper in class.
- **Core:** Practice Q12: describe Button, Entry, Text and Checkbutton, then one program using all four. *Rubric (10): each widget with options and methods (1½ each); program: all four placed (1), handler correct (2), output shown (1).*
- **Stretch:** "Your turn" in 5.8: a "Show password" check button that sets `show` to `""` or `"*"`.

**Use.** Notes 5.8, Figure 5.9, `extras.py` table · Exam: Q7, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.8b The canteen bill app

*60 min · Session 5 · Hard*

::: keyidea
In a larger app, keep widgets and handlers in a **class** and the calculation in a **separate function** with no widgets, so it can be tested without a window.
:::

**Open with.** Retrieval: 5.8 "Check yourself" question 2. Then the plan, before code: components; layout (items in a frame with `grid()`, the rest with `pack()`); events ("Total" → `show_bill`, "Clear" → `clear`); calculation in `make_bill()`.

**Board example.** Walk `canteen_app.py`: plan, `make_bill()`, class. A student orders 2 veg momo, 1 chowmein, 3 milk tea: 300 + 120 + 105 = 525; 10% is 52.50; total 472.50. `one` in the chowmein box empties the bill and shows `Chowmein: type a whole number`.

**Ask the class.**

1. "Why is `make_bill()` outside the class, with no widgets?" → **it can be tested without a window**.
2. "What does the bill box show if `write()` skips setting the state to `"normal"`?" → **nothing; `insert()` and `delete()` are ignored without an error**.
3. "Why was adding thukpa so easy?" → **the loop in `__init__` and `make_bill()` both read `MENU`**.

::: misconception
"The button does nothing." Give a fixed routine: read the console first; then look for brackets after `command=`; then put a `print()` in the first line of the handler.
:::

**In-class activity (23 min, pairs at one PC).** "Upgrade the canteen app": (1) thukpa Rs 180 in `MENU`; (2) a take-away box, Rs 20 after the discount, only if something was ordered, unticked by "Clear"; (3) Enter in any entry shows the bill. Before typing, pairs say which part changes: data, window or calculation. Test bill total: Rs 654.50. Trap: 7 lines in a `height=6` box hide the total; use `height=8`. Late? Upgrades 1 and 2 only.

**Check before moving on.** "Which Tkinter mistake did you make this week, and how did you find it?"

**Assign.**

- **Easy:** Practice Q14 (a), in pairs.
- **Core:** *Hostel gate pass* (1 week, teacher guide): `gate_pass.py` as a class; name and hours (1 to 12) validated, "Going home" check button, read-only `Text`; the pass built by a function with no widgets. *Rubric (10): frames, no mixing (2); class and handlers (2); validation (2); separate function and read-only Text (2); test table and component tree (1); explanation (1).*
- **Stretch:** Practice Q13: the hostel mess bill calculator as a class.

**Use.** Notes 5.8 "Putting it together" · Lab check: run `canteen_app.py` once and check the bill columns line up · Exam: Q8, Q13, Q14.
