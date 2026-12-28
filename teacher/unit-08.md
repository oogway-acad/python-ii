# Unit 8: Regular Expressions, Threads and Django Overview — Teacher Guide

## At a glance
**Hours:** 6 (six 60-minute sessions): three for regular expressions, two for threads, one for Django and the end of the course. Session 6 must be in the computer lab. Sessions 3 to 5 are better there.

**Learning objectives**
1. Write patterns with classes, special characters, quantifiers and groups.
2. Choose between `match()`, `search()`, `fullmatch()`, `findall()`, `split()` and `sub()`.
3. Check dates and emails, and explain what a pattern cannot check.
4. Create threads with `target=` and as a subclass; explain `start()`, `run()` and `join()`.
5. Explain when threads save time in Python.
6. Find a race condition and correct it with a lock.
7. Describe the life cycle of a thread.
8. Explain MVT and the path of a request, and make a one-page Django site.

**Hardest ideas**
- **A quantifier repeats only the part just before it** (8.3), and **groups change what `findall()` returns** (8.4 misconception).
- **`start()` makes a thread; `run()` does not** (8.7, "start() and run()").
- **One line of Python can be three steps**, and another thread can come between them (8.9, Figure 8.8).

**Prepare Django on the lab PCs several days before Session 6.** The install needs the internet and **Python 3.12 or newer**. If a whole class downloads at once, you can lose the session. The Windows commands in 8.11 were **not tested on Windows**; the site itself was tested on Linux with Django 6.1.4. On each PC, in Command Prompt:
1. Type `py --version`. Below 3.12, install a newer Python first.
2. Choose one way, and use it on all the PCs:
   - **Way A, as in the notes.** Do the first five lines of 8.11, Step 1 (up to `python -m pip install django`). In class, students open Command Prompt in the folder `web`, type `.venv\Scripts\activate`, and continue from `django-admin startproject college`. Make the `.venv` on each PC; do not copy one from another PC.
   - **Way B, without a virtual environment**, if the lab deletes student folders. Run `py -m pip install django` once. In class, students skip the `.venv` lines and write `py -m django startproject college`, `py manage.py startapp canteen` and `py manage.py runserver`.

   Do not mix them: a Django installed in Way B is not visible inside a `.venv`.
3. On **one** PC, do all four steps of 8.11 until `/menu/` appears in the browser. Press Ctrl+C to check that the server stops.

**No internet in the lab?** On another Windows PC with the same Python version, run `py -m pip download django -d django_pkgs`. Copy the folder to the lab PC on a USB stick, and run `py -m pip install --no-index --find-links django_pkgs django` (in Way A, with the environment active, write `python` instead of `py`). This worked on Linux; try it on one lab PC.

**Language tip:** keep these on the board. *Pattern = the shape of text.* *Match = text that fits.* *Thread = one line of work.* *Lock = only one at a time.* *View = decides; template = look.*

## Session plan

### Session 1 (60 min): split, special characters, dates (8.1, 8.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-6 | Retrieval starter: the 3 "Check yourself" questions | Before you start |
| 6-9 | Hook: the office's long file of messages | The big picture |
| 9-21 | `split(",")` fails on the canteen order; `re.split()` with Figure 8.2. Students read the pattern aloud, piece by piece | 8.1 |
| 21-29 | `guests.py`; then "Your turn": `"9:00-11:30 - Lab 2"` | 8.1 |
| 29-39 | Table of special characters; `12.50` also accepts `12x50`; `fullmatch()` | 8.2 |
| 39-43 | Vote with fingers: 8.2 "Check yourself" Q1 | 8.2 |
| 43-55 | `date_check.py`, Figure 8.3: which of the four texts pass step 1? Which pass step 2? | 8.2, Dates |
| 55-60 | Exit ticket, Session 1 | |

### Session 2 (60 min): Emails, quantifiers, match and findall (8.2, 8.3, 8.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 8.2 "Check yourself" Q3 | 8.2 |
| 5-12 | The email pattern, part by part; a wrong address that passes | 8.2, Emails |
| 12-24 | Quantifier table; `mobile.py` | 8.3 |
| 24-30 | Greedy and lazy with Figure 8.4 and the interactive page "Regex tester, step by step" | 8.3 |
| 30-35 | ConcepTest 1: vote, pair discussion, re-vote | 8.3 |
| 35-49 | The match object; the three forms of `findall()`; `marks_line.py` | 8.4 |
| 49-55 | "Your turn": `"momo x2, tea x3, lassi x1"` | 8.4 |
| 55-60 | Exit ticket, Session 2. Homework: the price "Your turn" in 8.3 | |

### Session 3 (60 min, lab): Classes, sub and search (8.5, 8.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 8.4 "Check yourself" Q1 and Q2 | 8.4 |
| 5-13 | Class table, the two meanings of `^`, `\b`, Nepali digits | 8.5 |
| 13-21 | `re.sub()`; `notice.py` with Figure 8.5 | 8.5 |
| 21-31 | `match()` and `search()` on the payment text; the table of six functions; Figure 8.6. Show `payments.py` | 8.6 |
| 31-36 | ConcepTest 2 | 8.6 |
| 36-55 | In-class activity: "Break the pattern" (see below) | 8.3 to 8.6 |
| 55-60 | Exit ticket, Session 3. Homework: Practice Q12 | Q12 |

### Session 4 (60 min, lab): Threads (8.7, 8.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 8.6 "Check yourself" Q1 | 8.6 |
| 5-17 | The cook and the momo; `kitchen.py` with Figure 8.7; then remove `t.join()` (8.7 "Check yourself" Q1) | 8.7 |
| 17-22 | `start_run.py` | 8.7 |
| 22-27 | ConcepTest 3 | 8.7 misconception |
| 27-39 | `bill_thread.py`; "Your turn": `SmsThread` | 8.7 |
| 39-49 | `notices.py`: students first calculate both times | 8.8 |
| 49-55 | The GIL; 8.8 "Check yourself" Q1 | 8.8 |
| 55-60 | Exit ticket, Session 4 | |

### Session 5 (60 min, lab): Synchronization and life cycle (8.9, 8.10)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 8.8 "Check yourself" Q2 | 8.8 |
| 5-13 | Human race condition (see "Common sticking points") | 8.9 |
| 13-25 | `fund_race.py` with Figure 8.8, then `fund_lock.py`; students choose the order on the interactive page "A race between two threads" | 8.9 |
| 25-30 | ConcepTest 4 | 8.9 |
| 30-42 | "Your turn": the last bus seat. Is the `if` inside the lock? | 8.9 |
| 42-55 | `life_cycle.py`, Figure 8.9; students close the book and draw the five states | 8.10 |
| 55-60 | Exit ticket, Session 5. Homework: Practice Q14 (b) | Q14 |

### Session 6 (60 min, lab): Django, and the end of the course (8.11, Connections)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 8.10 "Check yourself" Q1. Meanwhile open Command Prompt in `web` and activate the environment | 8.10 |
| 5-13 | Request, `urls.py`, view, response: Figure 8.10. Name model and template; do not build them | 8.11 |
| 13-33 | Build the site, Steps 1 to 4. Do each step on the projector and wait until all PCs are ready | 8.11 |
| 33-40 | "Your turn": the page `/hours/` | 8.11 |
| 40-43 | 8.11 "Check yourself" Q1 and Q2 | 8.11 |
| 43-55 | Close the course: "One canteen, eight units" (see below) | Connections |
| 55-60 | Exit ticket, Session 6; set the assignment | |

**One canteen, eight units (12 min).** Say: "The canteen owner wants one complete system. Which unit gives each part?" Read the parts aloud; pairs call out the unit. *Aligned bill (1). `Item` and `Order` classes (2). "Three plates" typed as text, or a missing file (3). The most sold item, with `Counter` (4). The cashier's window (5). Orders that are still there tomorrow (6). Orders sent to a screen in the kitchen (7). The window does not freeze while it sends; the menu on every phone (8).*

Then each student writes three lines on paper: one real problem at the college, the units it needs, and the smallest version that would work. Two or three students read theirs. Collect the papers: they are a start for project work. Finish with the last sentence of "Connections".

If you run late, cut the email pattern to three minutes and give `bill_thread.py` as reading. In Session 6, protect the last 12 minutes: if the site does not work on the PCs, show it on the projector and go on.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** What does `re.findall(r"no*", "no noo n")` return?
A. `['no', 'noo']`  B. `['no', 'noo', 'n']`  C. `['no', 'no']`  D. `['no noo n']`
**Answer: B.** A: thinks `*` needs at least one `o` (that is `+`). C: thinks `*` takes as little as it can. D: thinks `*` means "anything after `no`", as in `*.txt`.

**ConcepTest 2.** `text = "Rs 450"`. Which calls find something?
(1) `re.match(r"\d+", text)`  (2) `re.search(r"\d+", text)`  (3) `re.fullmatch(r"\d+", text)`
A. all three  B. only 2  C. 1 and 2  D. 2 and 3
**Answer: B.** A: thinks the three functions are the same. C: thinks `match()` looks everywhere. D: thinks `fullmatch()` means "find the full number", not "the whole text must fit".

**ConcepTest 3.** In which order are the letters printed?
```python
def work():
    time.sleep(1)
    print("B")

t = threading.Thread(target=work())
t.start()
print("A")
t.join()
print("C")
```
A. A B C  B. B A C  C. A C B  D. Nothing; there is an error
**Answer: B.** The brackets after `work` call it at once, in the main thread. A: did not see the brackets; this is the result of `target=work`. C: also thinks `join()` does not wait. D: thinks that `None` as a target is an error; the new thread simply does nothing.

**ConcepTest 4.** Two threads run `pay()` at the same time. `balance` starts at 1000, and `lock` is made once, outside. What is the final balance?
```python
def pay():
    global balance
    old = balance
    time.sleep(0.1)
    with lock:
        balance = old - 300
```
A. 400  B. 700  C. 1000  D. The program waits forever
**Answer: B.** Both threads read 1000 *before* the lock. A: thinks any lock makes the data safe. C: thinks a locked change is cancelled. D: confuses waiting for a lock with a deadlock.

## In-class activity
**"Break the pattern"** (19 min, Session 3, groups of four: two pairs)

The office wants a pattern for a time on the 24-hour clock, from `00:00` to `23:59`, always with two digits for the hour.

1. **Write (5 min).** Each pair writes one pattern and puts it in the program below.
2. **Attack (7 min).** The pairs exchange patterns on paper. Each pair looks for a wrong time that the other pattern accepts, or a good time that it refuses. Add new tests to the lists and run.
3. **Repair (4 min).** Each pair repairs its own pattern.
4. **Discuss (3 min).** Use the list below the output. Then ask the last question below.

```python
# time_check.py - which wrong times does a pattern let in?
import re

PATTERN = r"\d\d:\d\d"                  # put your pattern here

good = ["07:30", "00:00", "19:05", "23:59"]
bad = ["24:00", "07:60", "99:99", "7:30", "07.30", "07", "107:305", "1७:30"]
for text in good:
    if not re.fullmatch(PATTERN, text):
        print("Refused a good time:", text)
for text in bad:
    if re.fullmatch(PATTERN, text):
        print("Accepted a bad time:", text)
print("Finished")
```

```text
Accepted a bad time: 24:00
Accepted a bad time: 07:60
Accepted a bad time: 99:99
Accepted a bad time: 1७:30
Finished
```

What goes wrong with the common patterns:

- `\d\d.\d\d`: the dot means any one character, so it also accepts `07.30`.
- `[0-2]\d:[0-5]\d`: accepts `24:00`.
- `[01]\d|2[0-3]:[0-5]\d`: the bar divides the *whole* pattern. It accepts `07` and refuses `07:30`.
- `([01]\d|2[0-3]):[0-5]\d`: accepts only `1७:30`, because `\d` also fits Nepali digits (8.5).
- `([01][0-9]|2[0-3]):[0-5][0-9]`: nothing. It prints only `Finished`.

With `search()` in place of `fullmatch()`, even the last pattern accepts `107:305`.

**Last question:** "Use the last pattern with `findall()` on `Bus at 07:30 and 16:45, office closes at 17:00`. What do you get?" The answer is `['07', '16', '17']`, because there is one group. With `(?:...)` it is `['07:30', '16:45', '17:00']` (8.4 misconception).

## Exit ticket
**Session 1**
1. What does `[,;]` match? *(one character: a comma or a semicolon)*
2. `2026-02-30` fits the date pattern. Why do we need `strptime()`? *(a pattern checks the shape, not the calendar)*

**Session 2**
1. Write a pattern for a year of four digits. *(`\d{4}`)*
2. `findall()` finds nothing. What does it return? And `match()`? *(`[]`; `None`)*

**Session 3**
1. Which function checks that a whole input fits? *(`fullmatch()`)*
2. `re.sub(r"\s+", " ", text)` stands alone on a line, but `text` does not change. Why? *(the new string is not stored)*

**Session 4**
1. Which one makes a new thread: `t.run()` or `t.start()`? *(`t.start()`)*
2. Do threads make a long calculation faster on standard Python? Why? *(no; the GIL lets only one thread run Python code at a time)*

**Session 5**
1. Name the three steps in `balance = balance - 300`. *(read, calculate, write)*
2. Can a terminated thread be started again? *(no; make a new object)*

**Session 6**
1. Which file connects `/menu/` to a view? *(`urls.py`)*
2. Which topic of this course will you use first, and for what?

## Common sticking points
- **Regex looks like noise.** Never read a pattern as a whole. Cover it with paper and move the paper one piece at a time, saying each piece in words: "one or more digits, a real dot, two digits". For writing, start with one real example and replace it piece by piece.
- **`'NoneType' object has no attribute 'group'`.** Say: "The search came home with empty hands, and you asked to see what it found." Write `if m:` first, every time.
- **`[...]` and `(...)`.** Square brackets are *one seat*, with a list of who may sit there. Round brackets are *one team*: they stay together, and their text is reported separately.
- **Human race condition** (8 min). Write `Balance 1000` on the board. Two students are cashiers with paper; each must pay Rs 300. Call the steps aloud: "Both read. Both calculate. A writes. B writes." The board shows 700, but 600 has left the box. Repeat with one marker pen: only the holder may read *and* write. Now the board shows 400. The pen is the lock. Ask: "What if each cashier brings his own pen?" (8.9 "Check yourself" Q2.)
- **"Without `sleep()` my race program is correct."** The fault has only become rare. Compare with crossing a road without looking: nothing happened today, but that does not make it safe.
- **`join()`.** It does not start or stop anything. It is waiting at the bus park until a friend arrives.
- **Django commands fail.** Check in this order:

  | What you see | Likely cause |
  |---|---|
  | `django-admin` is not recognized, or `No module named django` | the environment is not active: no `(.venv)` before the prompt |
  | `can't open file ... manage.py` | wrong folder: do `cd college` once |
  | 404, "Page not found" | the line in `urls.py` is missing, or the address is `/` and not `/menu/`. The yellow page lists the paths that Django tried |
  | `TypeError: menu() missing 1 required positional argument: 'request'` | `views.menu()` in `urls.py`: remove the brackets |
  | `That port is already in use` | an old server is still running: stop it, or use `python manage.py runserver 8001` |

  There are two folders called `college`. `urls.py` is in the *inner* one, beside `settings.py`. The "unapplied migrations" warning is normal here. The student reads errors in the Command Prompt window, so keep it visible beside the browser.

## Assignment idea
**"The message desk"** (take-home, 1 week)
The file `messages.txt` has at least eight invented messages, one on each line, such as `Sita 9841000002 paid Rs 4,500 on 2026-12-10`. At least two are bad: no amount, or an impossible date. Write `desk.py`:
1. Read the file. With patterns, find the mobile number, amount and date in each line. Check the date with `datetime`. Print `Check by hand:` for a bad line.
2. Send a reply for each good line in its own thread. `time.sleep(1)` stands for the sending. Each thread adds its amount to one shared total, protected by a lock.
3. Wait for all the threads, then print the total, the time used, and all the good lines with the numbers hidden as in `notice.py`.

- Submit the program, the file and the output. Use no real phone numbers.
- In 60-100 words: which lines are in your critical section, and why is `time.sleep(1)` not there?

**Rubric (10 marks):** correct patterns as raw strings, `None` tested (3); date checked in two steps (1); threads started and joined in two loops (2); lock around the read-change-write only (2); hidden numbers and output (1); explanation (1).
