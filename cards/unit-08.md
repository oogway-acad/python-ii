# Unit 8: Regular Expressions, Threads and Django Overview — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 8.1 re.split() | 30 min | Easy | `[, ]` read as "comma, space" | Split a messy list, one pattern |
| 8.2 Special characters, dates, emails | 35 min | Medium | "it fits, so it's correct" | Date check in two steps |
| 8.3 Quantifiers | 30 min | Medium | `*` as "anything"; greedy matches | Mobile and price patterns |
| 8.4 match() and findall() | 25 min | Medium | groups change `findall()` output | Dictionary from a text line |
| 8.5 Character classes and sub() | 20 min | Medium | "`re.sub()` changes my string" | Hide numbers with groups |
| 8.6 search() and choosing a function | 35 min | Medium | `search()` used to check input | Practice Q12: six functions |
| 8.7 Threads: target= and subclasses | 35 min | Hard | `run()`, `target=work()` make no thread | `SmsThread` class |
| 8.8 Multi-threading and the GIL | 25 min | Medium | "more threads are always faster" | Time four messages |
| 8.9 Synchronization | 40 min | Hard | one Python line is three steps | Last bus seat with a lock |
| 8.10 Thread life cycle | 25 min | Easy | "asleep means dead"; starting twice | Draw, explain five states |
| 8.11 Django overview | 60 min | Medium | "the view is the look" | Add the page `/hours/` |

**Needs from before:** Python I Unit 1; Units 2, 3, 5–7. **Sets up:** students' own projects; Connections closes the course.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.1 re.split()

*30 min · Session 1 · Easy*

::: keyidea
A regular expression is a pattern: the *shape* of text. `re.split()` cuts text at a pattern, not at one fixed separator. Write every pattern as a raw string.
:::

**Open with.** The office's long file of student messages: phone numbers, dates and amounts are hidden inside. Then the canteen order `momo, tea;chowmein ,  lassi`: `split(",")` gives `['momo', ' tea;chowmein ', '  lassi']`.

**Board example.** `re.split(r"\s*[,;]\s*", order)` → `['momo', 'tea', 'chowmein', 'lassi']`. Read it piece by piece (Figure 8.2): spaces or none, one comma or semicolon, spaces or none. Then run `guests.py`: `if n` drops the `''` left by the last comma.

**Ask the class.**

1. "What does `[,;]` match?" → **one character: a comma or a semicolon**. "Both together" means they read brackets as a sequence.
2. "`re.split(r"\s+", "a  b c")`?" → **`['a', 'b', 'c']`**. Extra `''` items mean they think `+` does not join the spaces.
3. "Why does `re.split(r",", ",tea")` give two items?" → **the text starts with the separator, so `['', 'tea']`**.

::: misconception
"`[, ]` means a comma followed by a space." Use the *one seat* picture: square brackets are one seat with a list of who may sit there. `re.split(r"[, ]", "a, b")` gives `['a', '', 'b']`. Write `,\s*`.
:::

**Check before moving on.** "When is plain `text.split(",")` the better choice?" (one fixed separator, clean data: shorter and easier to read)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** The "Your turn": split `"9:00-11:30 - Lab 2"` into `['9:00', '11:30', 'Lab 2']`. *Rubric: raw string (1), hyphen as separator (1), `\s*` on both sides (1), correct output (1).*
- **Stretch:** Split `"500+20-35"` so the signs stay in the list. (Round brackets around the separator: `r"([+-])"`.)

**Use.** Notes 8.1, Figures 8.1–8.2 · Interactive: Regex tester, step by step · Exam: Q1, Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.2 Special characters, dates, emails

*35 min · Sessions 1–2 · Medium*

::: keyidea
Special characters have their own meaning; a backslash makes them ordinary (`\.` is a real dot). A pattern checks the **shape** of a date or email, never whether it is real.
:::

**Open with.** "You want the price `12.50`. Your pattern `12.50` also accepts `12x50`. Why?" Then show `bool(re.fullmatch(r"12\.50", "12x50"))` → `False`.

**Board example.** The table: `.`, `\d`, `\w`, `\s`, `^`, `$`, `|`. Then `date_check.py` with Figure 8.3: shape first with `fullmatch()`, then `datetime.strptime(text, "%Y-%m-%d")` in `try`/`except`. Which of `2026-12-15`, `15/12/2026`, `2026-99-99`, `2026-02-30` pass step 1? (all but `15/12/2026`) Step 2? (only `2026-12-15`). In Session 2, read the email pattern `[\w.+-]+@[\w.-]+\.\w+` part by part, then show that `sita..@college..np` passes.

**Ask the class.**

1. "Which does `r"Rs. 50"` accept in full: `Rs. 50`, `Rsx 50`, `Rs 50`?" → **`Rs. 50` and `Rsx 50`**. Choosing `Rs 50` means they forgot the dot needs one character.
2. "`2026-02-30` fits the date pattern. Why `strptime()`?" → **a pattern checks the shape, not the calendar**.
3. "Why does `is_date()` need `try`/`except`?" → **`strptime()` raises ValueError for an impossible date**; without it the program stops.

::: misconception
"The text fits the pattern, so the data is correct." `nobody@nowhere.np` fits the email pattern. A pattern is a rough check for typing mistakes; only a confirmation message proves an address exists. And do not check Bikram Sambat dates with `datetime`.
:::

**Check before moving on.** "Write a pattern for `35.00`." (`\d\d\.\d\d`)

**Assign.**

- **Easy:** The roll-number "Your turn": `BT-101-07` passes, `bt-101-7` fails.
- **Core:** Practice Q9: `read_date(text)` that raises ValueError and returns `"DD/MM/YYYY"`. *Rubric (5): `fullmatch()` pattern (1), ValueError for wrong shape (1), `strptime()` (1), groups build the result (1), tests in `try`/`except` (1).*
- **Stretch:** Practice Q14 (a): `is_valid(line)`, and two faults it cannot find.

**Use.** Notes 8.2, Figure 8.3 · Interactive: Regex tester, step by step · Exam: Q9, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.3 Quantifiers

*30 min · Session 2 · Medium (a hardest idea of the unit)*

::: keyidea
A quantifier repeats **only the part just before it**: `?` 0–1, `*` 0+, `+` 1+, `{m,n}`. It is greedy unless you add `?`.
:::

**Open with.** Write `\d\d\d\d\d\d\d\d\d\d` for a mobile number. "Easy to read? Easy to count?" Then: how do you write "one or more digits"?

**Board example.** The quantifier table. Then `mobile.py`: `(\+977-?)?9[78]\d{8}`. `9[78]` plus `\d{8}` is 2 + 8 = 10 digits; the brackets make the whole country code optional. Then greedy and lazy on `Order "momo" and "tea" now`: `".*"` gives one long match, `".*?"` and `"[^"]*"` give `'"momo"'` and `'"tea"'` (Figure 8.4).

**Ask the class.**

1. ConcepTest 1: "`re.findall(r"no*", "no noo n")`?" → **`['no', 'noo', 'n']`**. `['no', 'noo']`: thinks `*` needs one `o` (that is `+`). `['no', 'no']`: thinks `*` takes as little as it can. `['no noo n']`: reads `*` as in `*.txt`.
2. "What does `ha+` fit: `haaa`, `haha`, or both?" → **only `haaa`**. `(ha)+` would fit `haha`.
3. "Which does `\d{2,3}` fit in full: `7`, `77`, `777`, `7777`?" → **`77` and `777`**.

::: misconception
"`*` means anything, as in `*.txt`." That is Windows file search. Cover the pattern with paper and move it one piece at a time, saying each piece aloud. "Anything" is `.*`; a pattern starting with `*` gives `nothing to repeat at position 0`. Never put a space in the braces: `{1, 2}` is not a quantifier.
:::

**Check before moving on.** "Write a pattern for a four-digit year." (`\d{4}`)

**Assign.**

- **Easy:** 8.3 "Check yourself" question 3: `<.+>` on `<b>hi</b>`, and its correction.
- **Core:** The price "Your turn": one pattern for `Rs 450`, `Rs.450` and `Rs450`, not `Rs`. *Rubric: escaped optional dot (1), optional space (1), `\d+` (1), tested with `fullmatch()` (1).*
- **Stretch:** Practice Q8, with your own greedy/lazy example.

**Use.** Notes 8.3, Figure 8.4 · Interactive: Regex tester, step by step · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.4 match() and findall()

*25 min · Session 2 · Medium*

::: keyidea
`match()` looks only at the **start** and returns a match object or `None`. `findall()` returns a **list**, and the groups decide what is in it.
:::

**Open with.** The line `Ram: 78, Sita: 85, Gita: 91`. "Sometimes we ask: does it start right? Sometimes: give me every mark."

**Board example.** `m = re.match(r"(\w+): (\d+)", line)`: `m.group()` → `'Ram: 78'`, `m.group(1), m.group(2)` → `('Ram', '78')`, `m.span()` → `(0, 7)`. `re.match(r"\d+", "Ram: 78")` → `None`. Then the three forms of `findall()` on the same line: no group → whole matches; one group → `['78', '85', '91']`; two groups → tuples. Finish with `marks_line.py`: two groups give pairs for a dictionary comprehension; average 84.67, topper Gita.

**Ask the class.**

1. "`re.findall(r"\d", "Room 12")`? With `\d+`?" → **`['1', '2']`; `['12']`**. Same answer twice means they think `findall` takes whole numbers by itself.
2. "`findall()` finds nothing. What does it return? And `match()`?" → **`[]`; `None`**.
3. "`re.match(r"momo", "tea and momo")`?" → **`None`**: `momo` is not at the start.

::: misconception
"Brackets only group." They change `findall()`: `re.findall(r"(98|97)\d{8}", "Call 9841000002")` gives `['98']`. Use `(?:...)` to group without capturing. Also: groups are strings, so `int(m.group(2))` before you calculate, and test `if m:` before `.group()`.
:::

**Check before moving on.** "How many items are in each tuple from `re.findall(r"(\d+)-(\d+)-(\d+)", text)`?" (three, one per group)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** The "Your turn": `{'momo': 2, 'tea': 3, 'lassi': 1}` from `"momo x2, tea x3, lassi x1"`. *Rubric: two groups (1), `findall()` (1), dictionary comprehension (1), `int()` (1).*
- **Stretch:** From `Bus at 07:30 and 16:45`, get the full times with `findall()` while still grouping the hour choice.

**Use.** Notes 8.4, match-object and `findall()` tables · Interactive: Regex tester, step by step · Exam: Q3, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.5 Character classes and sub()

*20 min · Session 3 · Medium*

::: keyidea
A class in square brackets matches **one** character. `re.sub()` returns a **new** string; `\1`, `\2` put groups back into it.
:::

**Open with.** A notice on the board shows full phone numbers, and it must go online with the middle digits hidden. `replace()` cannot help: every number is different.

**Board example.** The class table: `[aeiou]`, `[0-9]`, `[^0-9]`, `[.+]`; a real hyphen goes last. `\btea\b` finds `tea`, not the `tea` in `teacher`. Then `notice.py` with Figure 8.5: `re.sub(r"\b(9[78])\d{6}(\d{2})\b", r"\1******\2", notice)` → `98******02`; the date turned with `r"\3/\2/\1"` → `30/12/2026`. Mention, for Nepali text: `\d` also fits Nepali digits `०`–`९`; write `[0-9]` for only 0–9.

**Ask the class.**

1. "`^` in `^[0-9]` and in `[^0-9]`?" → **start of the text; "not" a digit**. One meaning for both shows they read symbols without their place.
2. "One `re.sub()` that keeps only the digits of `"984-100 0002"`?" → **`re.sub(r"[^0-9]", "", ...)`** (`\D` also works).
3. "`re.sub(r"tea", "coffee", "teacher")`?" → **`'coffeecher'`**; fix with `r"\btea\b"`.

::: misconception
"`re.sub()` changes my string." Strings never change: `re.sub(r"\s+", " ", text)` alone on a line does nothing. Write `text = re.sub(...)`. And `"\1"` without `r` is a control character, not group 1.
:::

**Check before moving on.** "`re.sub(r"\s+", " ", text)` stands alone, but `text` does not change. Why?" (the new string is not stored)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** The "Your turn": `"Rai, Sita"` → `"Sita Rai"` with one `re.sub()`. *Rubric: two groups (1), raw replacement string (1), `\2 \1` order (1), result stored (1).*
- **Stretch:** Explain why `notice.py` does not hide `+9779841000002`, and why you must read the result before publishing.

**Use.** Notes 8.5, Figure 8.5, class table · Interactive: Regex tester, step by step · Exam: Q4, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.6 search() and choosing a function

*35 min · Session 3 · Medium*

::: keyidea
`search()` finds the **first** match anywhere. Check an input with `fullmatch()`; find something inside a text with `search()`. Test for `None` before `.group()`.
:::

**Open with.** `Dear sir, I paid Rs 4500 today.` The amount is not at the start and not the whole text. `re.match(r"Rs (\d+)", text)` → `None`; `re.search(...)` gives `('4500', 17)` for `m.group(1), m.start()`.

**Board example.** The table of six functions and Figure 8.6 ("What do you need?"). Show `payments.py`: two compiled patterns, `[\d,]*` for `Rs.12,000`, `if amount and date` sends the third message to "Check by hand"; total Rs 16500.

**Ask the class.**

1. ConcepTest 2: "`text = "Rs 450"`. Which find something: `match(r"\d+")`, `search(r"\d+")`, `fullmatch(r"\d+")`?" → **only `search()`**. "All three": thinks they are the same. "match and search": thinks `match()` looks everywhere. "search and fullmatch": reads `fullmatch` as "the full number".
2. "`re.search(r"\d+", "Room 12, floor 3").group()`?" → **`'12'`**, the first from the left.
3. "Check a password is only letters and digits: which function?" → **`fullmatch()`**; `search()` accepts one good character anywhere.

::: misconception
"`re.search(r"\d{10}", text)` checks a phone number." It accepts `abc98410000021234`. For `'NoneType' object has no attribute 'group'`, say: "The search came home with empty hands, and you asked what it found." Write `if m:` first, every time.
:::

**In-class activity (19 min, Break the pattern).** Pairs write a 24-hour time pattern for `time_check.py`, swap and attack each other's with bad times, repair, discuss. Only `([01][0-9]|2[0-3]):[0-5][0-9]` passes; `\d` lets in `1७:30`. Last question: `findall()` on `Bus at 07:30 and 16:45, office closes at 17:00` gives `['07', '16', '17']`; with `(?:...)` the full times.

**Check before moving on.** "Which function checks that a whole input fits?" (`fullmatch()`)

**Assign.**

- **Easy:** The "Your turn": room number from `"Lab moved to Room 204 today"`, or `No room`.
- **Core:** Practice Q12. *Rubric (10): six functions with purpose and result (6), mobile pattern (1), total with `int()` (1), hiding with groups (1), correct output (1).*
- **Stretch:** Practice Q2, then name two messages that would still fool `payments.py`.

**Use.** Notes 8.6, Figure 8.6, six-function table · Interactive: Regex tester, step by step · Exam: Q2, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.7 Threads: target= and subclasses

*35 min · Session 4 · Hard (a hardest idea of the unit)*

::: keyidea
Put the work in a function (`target=`) or in `run()` of a subclass. **`start()` makes the new thread; `run()` does not.** `join()` makes the caller wait.
:::

**Open with.** The canteen cook puts momo on the stove and takes the next order while it steams. Run `kitchen.py` with Figure 8.7: "taking the next order", "Ready: momo", "serving". Then remove `t.join()`: food is "served" before it is ready.

**Board example.** `start_run.py`: `t.run()` prints `Running in MainThread`, `t.start()` prints `Running in Worker`. Then `bill_thread.py`: `super().__init__()` first, work in `run()`, result in `self.total`, read after `join()` → `Total: Rs 305`.

**Ask the class.**

1. ConcepTest 3: `target=work()` with `sleep(1)`, print B in `work`, then A, `join()`, C → **B A C**. "A B C" missed the brackets; "A C B" also thinks `join()` does not wait; "error" thinks a `None` target fails.
2. "Which makes a new thread: `t.run()` or `t.start()`?" → **`t.start()`**.
3. "Why read `t.total` after `join()`?" → **`start()` returns at once; before `run()` ends the total may still be 0**.

::: misconception
"`Thread(target=cook("momo", 1))` cooks in a thread." The brackets call `cook` now, in the main thread. Write `target=cook, args=("momo", 1)`; for one argument keep the comma, `args=("momo",)`. And `join()` starts or stops nothing: it is waiting at the bus park for a friend.
:::

**Check before moving on.** "A student calls `t.run()` and says threads are not faster. Explain." (no new thread was made; call `start()`)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** The "Your turn": `SmsThread` that waits 0.5 s in `run()` and prints `Sent to 9800000001`. *Rubric: subclass of `Thread` (1), `super().__init__()` (1), work in `run()` (1), `start()` and `join()` (1).*
- **Stretch:** What happens if `super().__init__()` is left out of `BillThread`? (`RuntimeError` on `start()`)

**Use.** Notes 8.7, Figure 8.7, `target=` vs subclass table · Exam: Q5.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.8 Multi-threading and the GIL

*25 min · Session 4 · Medium*

::: keyidea
Threads shorten **waiting** (I/O-bound work). Because of the GIL, they do not speed up **calculating** (CPU-bound work) on standard Python.
:::

**Open with.** A program collects notices from three websites; almost all the time is waiting. Must the third site wait for the first? Students first calculate both times for `notices.py`.

**Board example.** `notices.py`: one by one 3 + 2 + 1 = 6 seconds; with threads only the longest wait, 3 seconds. Stress: start all, *then* join all; with both in one loop it is 6 seconds again. The GIL: only one thread runs Python code at a time; a waiting thread gives it up. Link to Unit 5: a long handler froze the window; start a thread in the handler, let only the main thread touch widgets, and check with `root.after(100, check)`.

**Ask the class.**

1. "Threads for (a) sending 200 emails, (b) primes below ten million?" → **(a) yes, waits overlap; (b) no, the GIL lets one thread calculate at a time**.
2. "Why two loops for `start()` and `join()`?" → **so all threads wait together**; one loop runs them one by one.
3. "`notices.py`: concurrent, parallel or both?" → **concurrent**: during `sleep()` no Python code runs; they only wait together.

::: misconception
"More threads always make a program faster." Ask: "Is the program waiting or calculating?" Only waiting overlaps. For CPU-bound work Python has `multiprocessing`; the free-threaded build (officially supported since 3.14) is a separate program, and normal `python` on Windows still has the GIL. Never depend on the order threads finish.
:::

**Check before moving on.** "Do threads make a long calculation faster on standard Python?" (no; the GIL)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** The "Your turn": four messages of 2 seconds each. (a) times one by one and with threads (8 s, about 2 s); (b) code it with `send(number)`. *Rubric: correct times (1), list comprehension of threads (1), separate start and join loops (1), timing printed (1).*
- **Stretch:** Practice Q13, first half: when multi-threading saves time in Python.

**Use.** Notes 8.8, I/O-bound vs CPU-bound table · Exam: Q6, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.9 Synchronization

*40 min · Session 5 · Hard (a hardest idea of the unit)*

::: keyidea
`balance = balance - 300` is three steps: read, calculate, write. Put the **whole** read-change-write inside `with lock:`, and use the **same** lock everywhere.
:::

**Open with.** The human race condition (8 min). Board: `Balance 1000`. Two student cashiers each pay Rs 300. "Both read. Both calculate. A writes. B writes." Board says 700, but 600 left the box. Repeat with one marker pen: only the holder may read and write. Now 400. The pen is the lock.

**Board example.** `fund_race.py` with Figure 8.8 → `Balance: Rs 700`. Then `fund_lock.py`: one `Lock()` made outside, read and write both inside `with lock:` → `Balance: Rs 400` (1000 − 300 − 300). Students choose the step order on the interactive page.

**Ask the class.**

1. ConcepTest 4: read `old` *before* `with lock:`, write inside → **700**. 400: thinks any lock makes data safe. 1000: thinks a locked change is cancelled. "Waits forever": confuses waiting for a lock with deadlock.
2. "What if each cashier brings his own pen?" (`Lock()` inside `pay()`) → **every call has its own lock; no one waits; Rs 700 again**.
3. "Why `with lock:` and not `acquire()`/`release()`?" → **it always releases, even on an exception**.

::: misconception
"Without `sleep()` my race program is correct." The fault has only become rare, like crossing a road without looking: nothing happened today. Python does not promise `-=` is safe. Also: two threads each holding one lock and waiting for the other is a deadlock; use one lock, or take locks in the same order.
:::

**Check before moving on.** "Name the three steps in `balance = balance - 300`." (read, calculate, write)

**Assign.**

- **Easy:** 8.9 "Check yourself" question 1: list the steps that lead to 700.
- **Core:** The last-bus-seat "Your turn": (a) what goes wrong, (b) fix with a lock. *Rubric: explains both see `seats > 0` (1), one shared lock (1), `if` inside the lock (1), output `Booked`, `Full`, `Seats left: 0` (1).*
- **Stretch:** Practice Q14 (b): why both forms get number 1, and the corrected program.

**Use.** Notes 8.9, Figure 8.8 · Interactive: A race between two threads · Exam: Q13, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.10 Thread life cycle

*25 min · Session 5 · Easy*

::: keyidea
A thread goes New → Runnable ⇄ Running → Terminated, with Blocked for waits. It can be **started only once**, and `is_alive()` is the only state Python shows.
:::

**Open with.** "A student calls `t.start()` a second time to repeat a job and gets an error. Why?"

**Board example.** The five-state table and Figure 8.9 (a teaching model). Run `life_cycle.py`: `New: False`, `Started: True`, `Terminated: False`, then `RuntimeError: threads can only be started once`. Point out: after `start()` the thread sleeps, so it is blocked but alive; during `join()` the *main* thread is blocked. Students close the book and draw the five states.

**Ask the class.**

1. "State of (a) a thread waiting for a lock, (b) a `Thread` before `start()`?" → **(a) Blocked, (b) New**.
2. "Why no arrow from Blocked straight to Running?" → **when the wait ends it is only ready; it must get its turn**.
3. "One of three threads raises an uncaught ValueError. The other two?" → **go on normally**; only that thread ends, and `join()` does not raise the error.

::: misconception
"`is_alive()` is False, so the thread has finished." It is also False for a thread never started, and a sleeping thread is alive (True). To repeat the work, make a new `Thread` object. There is no method to stop a thread from outside.
:::

**Check before moving on.** "Can a terminated thread be started again?" (no; make a new object)

**Assign.**

- **Easy:** The "Your turn": add `t.join(timeout=0.1)` and print `t.is_alive()` in `life_cycle.py`. (True: 0.1 s is shorter than the 0.5 s sleep.)
- **Core:** Practice Q10. *Rubric (5): diagram with five states and correct arrows (2), states explained (2), `is_alive()` and its values (1).*
- **Stretch:** Explain what a daemon thread is and when it is safe to use one.

**Use.** Notes 8.10, Figure 8.9, state table · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 8.11 Django overview

*60 min · Session 6 · Medium (lab; prepare Django on the PCs days before)*

::: keyidea
Request → `urls.py` chooses a view → the view (with a model and template if needed) returns the response. **View decides; template is the look.**
:::

**Open with.** The canteen wants its menu on every student's phone, with no installation. That means a website. Must we write the whole web server ourselves? Then Figure 8.10: browser, `urls.py`, view, model, template. Name model and template; do not build them.

**Board example.** Build the site on the projector, Steps 1–4, waiting until all PCs are ready: activate `.venv`, `startproject college`, `startapp canteen`, the `menu(request)` view returning `HttpResponse`, `path("menu/", views.menu)`, `runserver`, then `http://127.0.0.1:8000/menu/`. `/` gives 404: no empty path. Keep the Command Prompt visible beside the browser.

**Ask the class.**

1. "404, but the view is correct. Which file first?" → **`urls.py`**: no path fits the address.
2. "Which MVT part to (a) make the menu blue, (b) store a field "spicy"?" → **(a) template, (b) model**.
3. "Project or app?" → **project: whole site with settings; app: one part with one job**.

::: misconception
"The view is what the page looks like." In Django the view is Python code that *decides*; the look is the template. In MVC books the controller does roughly Django's view job. Fault table: no `(.venv)` → `No module named django`; `views.menu()` with brackets → `TypeError`; port in use → `runserver 8001`. `urls.py` is in the *inner* `college`.
:::

**In-class activity (12 min, One canteen, eight units).** Read the canteen system's parts aloud; pairs call out the unit (aligned bill → 1 … menu on every phone → 8). Each student writes one real college problem, the units it needs, and the smallest working version. Collect the papers.

**Check before moving on.** "Which file connects `/menu/` to a view?" (`urls.py`)

**Assign.**

- **Easy:** Practice Q7.
- **Core:** The "Your turn": page `/hours/` showing `Open 7 am to 6 pm`. *Rubric: view with `request` (1), returns `HttpResponse` (1), path line without brackets (1), page opens (1).*
- **Stretch:** Practice Q11, or Practice Q14 (c): Django or Tkinter for the exam office?

**Use.** Notes 8.11, Figure 8.10, MVT table · Lab: first Django site · Exam: Q7, Q11, Q14.
