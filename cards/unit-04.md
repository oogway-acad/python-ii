# Unit 4: Data Structures, Functions and Collections — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 4.1 List comprehensions | 25 min | Easy | where the `if` goes, and whether it needs `else` | Rewrite three loops as comprehensions |
| 4.2 Nested comprehensions | 22 min | Hard | outer loop last in a matrix, first in flattening | `transpose.py`: one list per subject |
| 4.3 Dictionary comprehensions | 13 min | Easy | inverting loses repeated values | Build, discount and filter a menu |
| 4.4 Default parameters | 30 min | Hard | "a fresh `[]` on every call" | Practice Q7: the trap and the cure |
| 4.5 Variable arguments | 10 min | Easy | `merge(all_menus)` instead of `merge(*all_menus)` | `count_all(*lists)` |
| 4.6a Sorting with a key | 20 min | Medium | `top = marks.sort()` gives `None` | Three orders of one record list |
| 4.6b Two-key sorts and stability | 25 min | Hard | most important key goes **last** | Practice Q8: district Z–A, name A–Z |
| 4.7 namedtuple() | 12 min | Easy | thinking `_replace()` changes the tuple | Practice Q9: namedtuple vs tuple vs class |
| 4.8 deque | 18 min | Medium | which end `maxlen` drops from | Undo history with `maxlen` |
| 4.9 ChainMap | 12 min | Medium | writes and deletes reach only the first map | Three-level settings |
| 4.10 Counter | 15 min | Easy | a string counts letters, not words | Best sellers and shortage |
| 4.11 OrderedDict | 8 min | Easy | "it keeps keys sorted" | Trace a recently-viewed list |
| 4.12 defaultdict | 20 min | Medium | reading a missing key adds it | Group and total canteen orders |
| 4.13–4.15 UserDict, UserList, UserString | 55 min | Hard | built-in `dict` methods skip your `__setitem__` | "Library report" (1 week) |

**Needs from before:** Python I comprehensions, `lambda`, sorting with `key=`, `get()`/`setdefault()`; Unit 2 classes, `super()`, `*args`/`**kwargs`; Unit 3 `raise` and `try`/`except`. **Sets up:** Unit 5 (containers hold the data behind windows) and Unit 6 (group, count and sort database rows).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1 List comprehensions

*25 min · Session 1 (lab) · Easy*

::: keyidea
A filter **after** `for` decides **which** items enter the list. An `if`/`else` **before** `for` decides **what** each item becomes.
:::

**Open with.** The canteen keeps 300 orders a day. The owner asks: which item sells most? Who are the top five customers? What were the last three orders? With loops, each answer is about ten lines. This unit gives shorter tools (Figure 4.1). Then show marks from a form: `["78", "", "91", "abs", "64"]`. Can one line clean it?

**Board example.** `clean_marks.py`: `marks = [int(m) for m in raw if m.isdigit()]` gives `[78, 91, 34]`; `["Pass" if m >= 40 else "Fail" for m in marks]` gives `['Pass', 'Pass', 'Fail']`. Trace one item through Figure 4.2: `for`, then `if`, then the front expression. Put the "position of `if`" table beside it.

**Ask the class.**

1. ConcepTest 1: `print([m if m >= 40 else 0 for m in [35, 78, 20]])`. A `[78]` · B `[0, 78, 0]` · C `[35, 78, 20]` · D SyntaxError → **B**. A: thinks every `if` is a filter. C: thinks the front only tests. D: thinks `if` may never stand before `for`.
2. "Why does `"abs"` not stop `clean_marks.py`?" → **the filter drops it before `int()` runs**. Without the filter, `int("abs")` raises a ValueError.
3. "`[n * 10 for n in range(6) if n % 2 == 1]`?" → **`[10, 30, 50]`**. Evens in the answer means they skipped the filter.

::: misconception
"`[m if m >= 40 for m in marks]` keeps the passes." SyntaxError: a front `if` needs `else`. Have them write the loop first, then move the pieces: the `append()` value to the front, `for` and `if` after it in the same order.
:::

**Check before moving on.** "Keep only the even numbers of `nums`." (`[n for n in nums if n % 2 == 0]`)

**Assign.**

- **Easy:** Practice Q1; the 4.1 "Your turn" (prices with VAT: `[169.5, 203.4, 67.8]`).
- **Core:** Take three loops from your Python I labs. Rewrite them as comprehensions: one filter, one `if`/`else`, one with both. Keep a fourth as a loop and say why. *Rubric (8): each comprehension correct with output (2 each), loop kept with a sound reason (2).*
- **Stretch:** Add `"78.5"` to `raw`. Explain why the filter drops it.

**Use.** Notes 4.1, Figures 4.1–4.2, position-of-`if` table · Interactive: A comprehension and its loop · Exam: Q1, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2 Nested comprehensions

*22 min · Session 1 (lab) · Hard*

::: keyidea
Brackets inside brackets build a list of lists. Two `for` parts in **one** pair of brackets flatten, with the outer loop **first**.
:::

**Open with.** A hall has rows of seats; a class has rows of marks. How do you build such a table in one line, and turn it back into one plain list?

**Board example.** `matrix_flat.py`: `[[row * col for col in range(1, 5)] for row in range(1, 4)]` gives `[[1, 2, 3, 4], [2, 4, 6, 8], [3, 6, 9, 12]]`; `[n for row in table for n in row]` flattens it. Write `flat_loop.py` beside the flatten line and draw arrows: first `for`, second `for`, front expression = `append()`. Then the table: outer loop written **last** (matrix), **first** (flatten). Show both on the interactive page.

**Ask the class.**

1. "`[[x, x + 1] for x in (1, 5)]` and `[y for x in (1, 5) for y in (x, x + 1)]`?" → **`[[1, 2], [5, 6]]` and `[1, 2, 5, 6]`**. Mixing them up: they are not looking at the brackets.
2. "Why does `[n for n in row for row in table]` give a NameError?" → **the `for` parts run left to right, so `row` is used before it exists**. They are reading it like the matrix form.
3. "`grid = [[0] * 3] * 2`, then `grid[0][0] = 9`. What is `grid`?" → **`[[9, 0, 0], [9, 0, 0]]`**. `* 2` repeats a reference to the same inner list. Fix: `[[0] * 3 for _ in range(2)]`.

::: misconception
"The outer loop always goes last." Only when building a matrix. When flattening it goes first. Rule for the lab: write the plain nested loop, then copy the `for` lines in the same order.
:::

**Check before moving on.** "Which loop is written first when you flatten?" (the outer one)

**Assign.**

- **Easy:** Practice Q2; the `week` "Your turn" (`[4, 6, 5, 5]`; `[[8, 0, 12], [10, 10, 0]]`).
- **Core:** Homework `transpose.py`: one list per subject from the marks matrix, then each subject's average. *Rubric (5): `[[78, 91], [64, 58], [85, 70]]` (2), averages `[84.5, 61.0, 77.5]` (1), says which loop is outer and why (2).*
- **Stretch:** Explain why `[[0] * 3] * 2` prints correctly yet is wrong, and show the safe version.

**Use.** Notes 4.2, Figure 4.3, building-vs-flattening table · Interactive: A comprehension and its loop · Exam: Q2, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3 Dictionary comprehensions

*13 min · Session 1 (lab) · Easy (teach quickly)*

::: keyidea
`{key: value for ...}` builds a dictionary. A repeated key keeps only its **last** value. With no colon, the braces build a **set**.
:::

**Open with.** You have a list of items and a list of prices, and want a menu you can search by name. At Dashain every price drops by 10%. Do you need a loop each time?

**Board example.** `menu_sale.py`, one line at a time:

- `menu = {name: price for name, price in zip(names, prices)}` → `{'momo': 180, 'thukpa': 200, 'tea': 35}`
- `sale = {item: round(p * 0.9) for item, p in menu.items()}` → `{'momo': 162, 'thukpa': 180, 'tea': 32}`
- add `if p < 170` to filter → `{'momo': 162, 'tea': 32}`
- `by_price = {p: item for item, p in menu.items()}` inverts: `by_price[200]` is `'thukpa'`
- `sorted({len(name) for name in names})` → `[3, 4, 6]` (a set comprehension)

**Ask the class.**

1. "What happens if two items cost the same and we invert?" → **the last one wins; the other disappears**. If they say "both stay", remind them keys are unique.
2. "How does Python know `{n for n in nums}` is a set?" → **there is no colon**. A wrong answer means they think braces always mean a dictionary.
3. "Map 1 to 4 to their cubes." → **`{n: n ** 3 for n in range(1, 5)}`**, giving `{1: 1, 2: 8, 3: 27, 4: 64}`.

::: misconception
"Inverting never loses data." Run `{p: i for i, p in {"tea": 35, "coffee": 35}.items()}` and let them see `{35: 'coffee'}`. Invert only when the values are unique; to keep everyone, group them (4.12).
:::

**Check before moving on.** "Write the start of a dictionary comprehension over a dictionary `marks`." (`{name: m for name, m in marks.items() ...}`)

**Assign.**

- **Easy:** The 4.3 "Your turn" as homework (passes plus 2 bonus marks: `{'Sita': 80, 'Gita': 93}`).
- **Core:** From two lists of five canteen items and prices, build the menu, a 10% sale menu and a "below Rs 100" menu. *Rubric (6): `zip()` used correctly (2), sale rounded (2), filter correct (2).*
- **Stretch:** Invert a menu where two items cost the same. Show what is lost and why.

**Use.** Notes 4.3 · Interactive: A comprehension and its loop · Exam: Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4 Default parameters

*30 min · Session 2 · Hard*

::: keyidea
A default is created **once**, when the `def` line runs. For a list, dict or set, use `None` and create the object in the body.
:::

**Open with.** A library program lends a book to Sita, then one to Hari, and Hari's card shows Sita's book too. Nobody wrote code to share them. Students predict `hari` **before** you run `lend_trap.py`.

**Board example.** `def lend(book, card=[]): card.append(book); return card`. Output: `([],)`, then `['Python', 'Physics']`, then `True (['Python', 'Physics'],)`. Draw Figure 4.4: both calls point to the one list. Then the cure in `student_card.py`: `books=None`, and `if books is None: books = []` in the body, giving `['Python'] []`.

**Ask the class.**

1. ConcepTest 2: `add(x, box=[])` appends and returns `box`; `a = add(1)`, `b = add(2, [])`, `c = add(3)`; `print(len(a), len(b), len(c))`. A `1 1 1` · B `1 1 2` · C `2 1 2` · D `1 2 3` → **C**. A: fresh list each time. B: thinks `a` is a copy. D: thinks the caller's list is shared too.
2. "Why is `def fee(amount, rate=0.13)` safe?" → **a float is immutable; no call can change it**.
3. "`my_card = []`, then `lend("Python", my_card)` with `card = card or []` in the body. What is `my_card`?" → **still `[]`**. An empty list is false, so `or` makes a new list. This is why we test `is None`.

::: misconception
"The default is a fresh empty list each time." Put one real notebook on your desk: that is the `def` line. Two students with no notebook must write in it and see each other's work. With `None`, you hand out a new notebook at each call.
:::

**Check before moving on.** "When does Python create a default value?" (once, when the `def` line runs)

**Assign.**

- **Easy:** Practice Q3; the `count_vote()` "Your turn".
- **Core:** Practice Q7. *Rubric (5): defaults made once at `def` time (1), mutable default shared (1), program with correct output (1), corrected with `None` (1), why the correction works (1).*
- **Stretch:** `def log(msg, t=time.time()):` records the wrong time. Explain which time, and correct it.

**Use.** Notes 4.4, Figure 4.4 · Exam: Q3, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.5 Variable arguments

*10 min · Session 2 · Easy (teach quickly)*

::: keyidea
In a definition, `*` and `**` **collect** arguments. In a call, they **unpack** them.
:::

**Open with.** "Unit 2 taught `*args` and `**kwargs`. Today, one new use: merge **any number** of price lists." Teach only the collect/unpack idea; the rest is Unit 2.

**Board example.** `merge_menus.py`:

- `def merge(*menus, **changes):`
- `result = {item: p for menu in menus for item, p in menu.items()}`, then `result.update(changes)`
- `merge(food, drinks, tea=40)` → `{'momo': 180, 'thukpa': 200, 'tea': 40, 'lassi': 90}`
- `merge()` → `{}`

Point out: `menus` is the tuple `(food, drinks)`; later values win, as in 4.3; `food` and `drinks` do not change.

**Ask the class.**

1. "Inside `merge(food, tea=40)`, what are `menus` and `changes`?" → **`(food,)` and `{'tea': 40}`**. If they say `menus` is `food`, they forget `*` always makes a tuple.
2. "Why is `merge()` with nothing not an error?" → **`*menus` accepts zero or more; it is the empty tuple `()`**.
3. "`all_menus = [food, drinks]`. What does `merge(all_menus)` do?" → **fails: `menus` holds one list, and `.items()` fails**. Write `merge(*all_menus)`.

::: misconception
"`merge(all_menus)` passes all the menus." It passes one list. Write the definition and the call side by side on the board: the same `*` collects on the left and unpacks on the right (Unit 2, topic 2.12).
:::

**Check before moving on.** "In a call, what does `*` do to a list?" (unpacks it into separate arguments)

**Assign.**

- **Easy:** 4.5 "Check yourself" 1 and 2.
- **Core:** Homework `count_all(*lists)`: one dictionary of how many times each item appears in all the lists. *Rubric (4): uses `*lists` (1), flattens with a comprehension (1), correct counts, e.g. `{'momo': 1, 'tea': 3, 'lassi': 1}` (2).*
- **Stretch:** Call `count_all()` with a list of lists, using unpacking, and with no arguments. Explain both outputs.

**Use.** Notes 4.5 · Unit 2, topic 2.12 · Exam: no direct question (links Unit 2).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.6a Sorting with a key

*20 min · Session 2 · Medium*

::: keyidea
`key=` says **what to compare**: Python calls it once per item and compares the results. `sorted()` returns a new list; `.sort()` changes the list and returns `None`.
:::

**Open with.** "`sorted()` gives you a photo of the new order. `.sort()` moves the furniture and gives you nothing."

**Board example.** At the `>>>` prompt:

- `sorted(["sita", "Uma", "gita"])` → `['Uma', 'gita', 'sita']`; with `key=str.lower` → `['gita', 'sita', 'Uma']`
- `sorted(rows, key=itemgetter(2), reverse=True)` → Om, Gita, Sita. Om and Gita tie on 91 and **keep their order**
- `itemgetter(1, 0)(rows[0])` → `('BCA', 'Sita')`: course, then name

Then the key table: `itemgetter` (tuples, dicts), `attrgetter` (objects), `len`/`str.lower`, `lambda` (a calculated value). One-pass tuple key: `key=lambda s: (-s.marks, s.name)`. The minus works on numbers only.

**Ask the class.**

1. "`top = marks.sort(reverse=True)`, then `print(top)`?" → **`None`**. Use `top = sorted(marks, reverse=True)`.
2. "Why does `'Uma'` come before `'gita'`?" → **capital letters come before small letters**. Use `key=str.lower` for names.
3. "A key for words: longest first, then A to Z?" → **`key=lambda w: (-len(w), w)`**. If they write `-w`, they do not know the minus fails on strings.

::: misconception
"`reverse=True` reverses the ties too." It does not: Om stays before Gita. Show the output again and circle the tie.
:::

**Check before moving on.** "What does `names.sort()` return?" (`None`)

**Assign.**

- **Easy:** 4.6 "Check yourself" 1 (homework).
- **Core:** Give five `(name, course, marks)` tuples. Print three orders: marks high to low; names ignoring case; course then name with `itemgetter(1, 0)`. *Rubric (5): each correct key (1 each), `sorted()`/`.sort()` used correctly (2).*
- **Stretch:** Explain why a tuple key cannot sort names **Z to A** with marks high to low.

**Use.** Notes 4.6 ("Choosing a key", key table) · Exam: Q8, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.6b Two-key sorts and stability

*25 min · Session 3 (lab) · Hard*

::: keyidea
All Python sorts are **stable**: ties keep their order. In several passes, sort by the **least** important key first and the **most** important key **last**.
:::

**Open with.** Human sort: six students hold a name and a mark, with two pairs of equal marks. They line up by name, then by marks; students with equal marks must not pass each other. Ask: what would happen in the other order?

**Board example.** `merit_list.py` with Figure 4.5:

- pass 1: `sorted(students, key=attrgetter("name"))` → Bal, Gita, Om, Sita
- pass 2: `.sort(key=attrgetter("marks"), reverse=True)` → Gita, Om, Bal, Sita
- the one-pass tuple key gives the same list (`True`)

If time allows, the second half: course Z to A, name A to Z. You cannot write `-s.course`, so two passes give BIT Bal, BIT Om, BCA Gita, BCA Sita.

**Ask the class.**

1. ConcepTest 3: `rows` sorted by marks with `reverse=True`, then by name. Order? A Gita, Sita, Bal, Om · B Bal, Gita, Om, Sita · C Sita, Gita, Bal, Om · D Sita, Om, Gita, Bal → **B**. A: thinks the first sort decides the main order. C: thinks the second sort does nothing. D: thinks `reverse=True` stays on.
2. "Why do two passes work only because the sort is stable?" → **the second pass sees ties; only a stable sort keeps the first pass's order inside them**. Otherwise pass 1 is wasted.

::: misconception
"Sort by the most important key first." The **last** sort decides the main order; earlier sorts survive only inside its ties. If students still doubt, repeat the human sort in the wrong order.
:::

**Check before moving on.** "Course A to Z, then name A to Z, in two passes. Which do you sort by first?" (name)

**Assign.**

- **Easy:** The `sales` "Your turn" (`[('tea', 90), ('momo', 40), ('lassi', 40)]`).
- **Core:** Practice Q8. *Rubric (5): sorts by name first (1), by district second with `reverse=True` (1), correct program and output (2), stability explained (1).*
- **Stretch:** Practice Q13 (b), the customer list only: highest spending first, ties A to Z. Do it with a tuple key **and** with two passes; show they match.

**Use.** Notes 4.6, Figure 4.5 · Exam: Q8, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.7 namedtuple()

*12 min · Session 3 (lab) · Easy (teach quickly)*

::: keyidea
A namedtuple is an **immutable record**: a tuple you can also read by name.
:::

**Open with.** Write `row[2] * row[1]`. "Which is the price and which is the quantity?" A plain tuple makes the reader remember positions.

**Board example.** `order_line.py`:

- `Order = namedtuple("Order", ["item", "qty", "price"], defaults=[0])`
- `line = Order("momo", 3, 180)`; `line.qty * line.price` → `540`; `line[1]` → `3`; `line == ("momo", 3, 180)` → `True`
- `changed = line._replace(qty=4)` → `changed.qty` is 4, `line.qty` is still 3
- `Order("tea", 2)` → `price=0`: `defaults` fills from the **right**

Skip `_asdict()` and `defaults` if time is short.

**Ask the class.**

1. "After `line._replace(qty=4)`, what is `line.qty`?" → **3**. It returns a changed copy; `line.qty = 4` gives `AttributeError: can't set attribute`.
2. "`Point(2, 3) == Size(2, 3)`?" → **True: tuples compare only values**. The trap: a point and a size are different things, and Python will not warn you.
3. "When would you write a class instead?" → **when the data must change, or needs its own methods**.

::: misconception
"`line._replace(qty=4)` changes `line`." Always write it on the board with an assignment: `line = line._replace(qty=4)`. No assignment, no change.
:::

**Check before moving on.** "One difference between a namedtuple and a dictionary?" (immutable; same fields in every record; `line.qty`, not `line["qty"]`. In a dictionary, assigning to a mistyped key silently adds a new key.)

**Assign.**

- **Easy:** The topper "Your turn" (`max()` with `attrgetter("marks")`: Hari).
- **Core:** Practice Q9. *Rubric (5): definition (1), example with access by name (1), comparison with a tuple (1½), comparison with a class (1½).*
- **Stretch:** Make five `Order` records. Show that indexing, unpacking and sorting by price with `attrgetter("price")` all still work.

**Use.** Notes 4.7 · Exam: Q9, Q12, Q13 (a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.8 deque

*18 min · Session 3 (lab) · Medium*

::: keyidea
Use a deque when items enter or leave at the **ends**. Add `maxlen` to keep only the newest ones.
:::

**Open with.** Bank tokens: first come, first served. `tokens.pop(0)` works, but every other item moves left. Run the guide's `pop_race.py`: emptying 200,000 items took about 3.3 s for a list and 0.01 s for a deque (times differ; try `50_000` on a slow PC). Show `perf_counter()`, do not teach it.

**Board example.** `token_queue.py` with Figure 4.6:

- `tokens = deque(["Sita", "Hari"])`; `append("Gita")` at the back; `appendleft("Grandma")` at the front
- `while tokens: print("Serving", tokens.popleft())` → Grandma, Sita, Hari, Gita
- `recent = deque(maxlen=3)` fed four orders → `deque(['tea', 'lassi', 'thukpa'], maxlen=3)`

`popleft()` on an empty deque raises `IndexError`, so test `while tokens:`.

**Ask the class.**

1. "`d = deque([1, 2, 3], maxlen=3)`; `d.append(4)`; `d.appendleft(9)`. Now?" → **9, 2, 3**. A full deque drops from the **other** end, here the 4.
2. "Which two methods turn a deque into a stack?" → **`append()` and `pop()`** (or `appendleft()` and `popleft()`).
3. "Why does `deque(file, maxlen=100)` use little memory?" → **it never holds more than 100 lines**. A list would keep the whole file.

::: misconception
"A deque is a faster list, so always use it." It is fast only at the ends. `d[50000]` is slow and `d[0:2]` raises a TypeError. Access by position: use a list.
:::

**Check before moving on.** "Which method serves the first customer in the queue?" (`popleft()`)

**Assign.**

- **Easy:** 4.8 "Check yourself" 1 and 2.
- **Core:** An undo history of the last 20 actions: add 25 actions to `deque(maxlen=20)`, undo three, print what is left. *Rubric (5): `maxlen=20` used (1), undo takes from the same end with `pop()` (2), output shows the oldest five dropped (2).*
- **Stretch:** Why is `deque(maxlen=3)` wrong for "the last three **different** items viewed"? (Preview of 4.11.)

**Use.** Notes 4.8, Figure 4.6 · Exam: Q12, Q13 (a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.9 ChainMap

*12 min · Session 4 (lab) · Medium (teach quickly; self-study if late)*

::: keyidea
A ChainMap **reads** from all its maps, first match wins, but **writes and deletes only in the first**.
:::

**Open with.** An app has default settings, and each user changes a few. You want "the user's value if there is one, otherwise the default", without copying everything.

**Board example.** `app_settings.py` with Figure 4.7:

- `settings = ChainMap(user, defaults)` → `settings["language"], settings["font"]` gives `Nepali 12`
- `defaults["font"] = 14` → `settings["font"]` is now 14: a live view, not a copy
- `settings["theme"] = "dark"` → goes into `user`; `defaults["theme"]` stays `light`

Contrast `defaults | user` (Python 3.9+): a merged **copy**, where the **last** dictionary wins. In a ChainMap the **first** wins.

**Ask the class.**

1. "`del settings["theme"]`, then `settings["theme"]`?" → **`'light'`**: the key left `user`, so the search reaches `defaults`.
2. Practice Q6: `c = ChainMap({"a": 1}, {"a": 5, "b": 2})`, then `c["b"] = 9`. → **`{"a": 1, "b": 9}` and `{"a": 5, "b": 2}`**. Changing the second dictionary means they think writes go where the key was found.
3. "Why does the app put `user` before `defaults`?" → **first match wins, so the user's value must be found first**.

::: misconception
"Deleting through the ChainMap deletes everywhere." Run `del settings["font"]`: KeyError, although `settings["font"]` can be read. `font` is only in `defaults`.
:::

**Check before moving on.** "In `ChainMap(user, defaults)`, which dictionary receives a new value?" (`user`)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Settings in three layers: `ChainMap(today, user, defaults)`. Show one lookup answered by each layer, and one write. *Rubric (4): correct order of maps (1), three lookups explained (2), write lands in `today` (1).*
- **Stretch:** When would you prefer `defaults | user`? Give a case (e.g. sending the final settings).

**Use.** Notes 4.9, Figure 4.7 · Exam: Q6, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.10 Counter

*15 min · Session 4 (lab) · Easy*

::: keyidea
Give `Counter` an iterable and it counts the items. `most_common()` ranks them.
:::

**Open with.** "Which item sold most today?" With a plain dictionary you write `count[x] = count.get(x, 0) + 1` in a loop, then sort. Python has a class for this job.

**Board example.** `best_seller.py`:

- `sold = Counter(orders)` → `Counter({'momo': 3, 'tea': 2, 'lassi': 1})`
- `sold.most_common(2)` → `[('momo', 3), ('tea', 2)]`; ties keep the order first met
- `sold["pizza"], "pizza" in sold` → `0 False`: a missing item gives 0 and is **not** added
- `sold.update(["tea", "tea"])` **adds** counts → tea is 4, total 8
- `stock - sold` → `Counter({'momo': 7, 'lassi': 4})`: only counts above zero; tea (4 − 4) is gone

**Ask the class.**

1. "`Counter([1, 1, 2])[3]`? And a plain dictionary?" → **0; a plain dict raises KeyError**.
2. "What does `Counter("momo tea momo")` count?" → **characters, including spaces**. Split first: `Counter("momo tea momo".split())`.
3. "Stock has 2 teas, 5 are ordered. Why is `stock - orders` a poor way to find the shortage?" → **2 − 5 is below zero, so tea disappears**. `orders - stock` gives `Counter({'tea': 3})`.

::: misconception
"`update()` replaces counts, as in a dict." In a Counter it **adds**. Run `sold.update(["tea", "tea"])` and print `sold["tea"]` before and after.
:::

**Check before moving on.** "Most common letter of `"pokhara"`?" (`Counter("pokhara").most_common(1)` → `[('a', 2)]`)

**Assign.**

- **Easy:** The "pokhara" "Your turn"; 4.10 "Check yourself" 1.
- **Core:** Count a day of ten canteen orders. Print the top three items and, using a stock Counter, the items that ran short. *Rubric (5): Counter built from the list (1), `most_common(3)` (1), shortage with `orders - stock` (2), output shown (1).*
- **Stretch:** Redo `count_all(*lists)` (4.5) with a Counter and compare the code length.

**Use.** Notes 4.10 · Exam: Q5, Q12, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.11 OrderedDict

*8 min · Session 4 check (self-study after Session 3) · Easy*

::: keyidea
A plain `dict` already keeps insertion order (Python 3.7+). Use OrderedDict only to **move** keys, **remove the oldest**, or **compare with order**.
:::

**Open with.** "Older books say: use OrderedDict, because a dictionary has no order. Is that still true?" No. Students will meet it in older code; tell them self-study topics can be examined (Q4).

**Board example.** Only if the self-study answers are weak. The difference table: `==` (order matters between two OrderedDicts), `move_to_end(key, last=True)`, `popitem(last=False)`. At the prompt:

- `dict(a=1, b=2) == dict(b=2, a=1)` → `True`
- `OrderedDict(a=1, b=2) == OrderedDict(b=2, a=1)` → `False`
- `OrderedDict(a=1, b=2) == dict(b=2, a=1)` → `True` (the trap)

Then `recent_items.py`: the last three **different** products viewed; final line `['shoes', 'phone', 'watch']`.

**Ask the class.**

1. 4.11 "Check yourself" 2: "Without `move_to_end()`, what is `recent` after `watch`?" → **`['bag', 'shoes', 'watch']`**. `phone` stays first, so it is removed as the "oldest".
2. "`d = OrderedDict(a=1, b=2, c=3)`; `d.move_to_end("c", last=False)`; `d.popitem()`?" → **`('b', 2)`**. Order is now c, a, b.
3. "Does OrderedDict keep its keys sorted?" → **No: insertion order**. For sorted keys, loop over `sorted(d)`.

::: misconception
"Assigning to an existing key moves it to the end." It does not. That is exactly why `recent_items.py` needs `move_to_end()`.
:::

**Check before moving on.** "Two things OrderedDict can do that `dict` cannot?" (any two: `move_to_end()`, `popitem(last=False)`, order-sensitive `==`)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Change `recent_items.py` to keep two items, and trace the printed list for each view by hand. *Rubric (4): each line of the trace correct (½ each, 5 lines), `move_to_end()` role explained (1½).*
- **Stretch:** Explain why `deque(maxlen=3)` fails at this task.

**Use.** Notes 4.11, difference table · Exam: Q4, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.12 defaultdict

*20 min · Session 4 (lab) · Medium*

::: keyidea
`defaultdict(list)` groups and `defaultdict(int)` totals. But every `d[key]` on a missing key **adds** that key.
:::

**Open with.** Group students by course. In a plain dictionary, the first student of each course gives a KeyError unless you use `setdefault()`.

**Board example.** `group_course.py` with Figure 4.8:

- `groups = defaultdict(list)`, `paid = defaultdict(int)`
- in the loop: `groups[course].append(name)`; `paid[course] += fee`
- → `{'BCA': ['Sita', 'Gita'], 'BIT': ['Hari']}` and `{'BCA': 800, 'BIT': 700}`
- `groups["BBA"], "BBA" in groups` → `[] True`: just **reading** added a course

The factory runs again for every missing key, so each course gets its **own** list.

**Ask the class.**

1. ConcepTest 4: `groups["BCA"].append("Sita")`; `if groups["BIT"]: ...`; `groups.get("BBA")`; `print(len(groups))`. A `1` · B `2` · C `3` · D KeyError → **B**. A: thinks reading never changes it. C: thinks `get()` adds too. D: thinks it is a plain `dict`.
2. "Why `defaultdict(list)`, not `defaultdict(list())`?" → **it needs a function to call for each key; `list()` is one empty list, not callable**. The recipe, not one cooked plate.
3. "What does `defaultdict(0)` do?" → **`TypeError: first argument must be callable or None`**. Use `int`, or `lambda: 100`.

::: misconception
"Checking a key is harmless." `if groups[c]:` adds `c`, and the report later shows empty courses. To look without adding, use `if c in groups:` or `groups.get(c)`.
:::

**Check before moving on.** "`c` is a Counter, `d` a `defaultdict(int)`, both empty. After `c["x"]` and `d["x"]`, which contains `"x"`?" (only `d`)

**Assign.**

- **Easy:** Practice Q5 (pairs, in class); the `by_letter` "Your turn".
- **Core:** From the Q13 canteen lines, build items per customer (`defaultdict(list)`) and total spent per customer (`defaultdict(int)`). Check a customer who never ordered without adding them. *Rubric (5): grouping correct (2), totals correct (2), check uses `in` or `get()` (1).*
- **Stretch:** Practice Q13 (c).

**Use.** Notes 4.12, Figure 4.8 · Exam: Q5, Q12, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.13–4.15 UserDict, UserList, UserString

*55 min · Session 5 · Hard (4.13 taught; 4.14–4.15 self-study, checked in class)*

::: keyidea
To change how a dict, list or string behaves, subclass `UserDict`, `UserList` or `UserString`. Built-in `dict` methods **bypass** your `__setitem__`; UserDict methods use it.
:::

**Open with.** Run `price_check.py` and ask: "Where is the error message?" The silence **is** the lesson. A guard stands at the front gate while goods come in by the back gate (Figure 4.9).

**Board example.** `PriceDict(dict)` and `PriceUser(UserDict)` both override `__setitem__` to raise ValueError for a negative price. `PriceDict(tea=-35)` and `.update(momo=-180)` → `{'tea': -35, 'momo': -180}`, no error. `PriceUser` → `create -> bad price for tea`, `update -> bad price for momo`. Then two lines: `m[2:].average()` works on a `Marks(UserList)`; `Name(...).title()` is still a `Name`.

**Ask the class.**

1. "In `PriceDict`, which are checked: `m["x"] = -1`, `m.update(x=-1)`, `m.setdefault("x", -1)`?" → **only `m["x"] = -1`**.
2. "Inside `PriceUser.__setitem__`, why is `self[item] = price` a mistake?" → **it calls itself without end (RecursionError)**. Use `super().__setitem__()` or `self.data`.
3. 4.14 "Check yourself" 1: "Why does `PlainMarks([60, 70, 80])[1:].average()` fail?" → **a slice of a `list` subclass is a plain `list`**.

::: misconception
"A UserDict is a dict." `isinstance(PriceUser(), dict)` is False; pass `d.data`. Likewise `", ".join([n, "Hari"])` fails for a UserString; use `str(n)`.
:::

**In-class activity (20 min, groups of three, "Which container?").** Eight cards; choose (6 min), defend against another group (8), check with the "Which container when?" table (6). Answers: namedtuple · Counter · `defaultdict(list)` · `deque(maxlen=2)` · set · ChainMap · OrderedDict · UserDict subclass. Accept good reasons; cards 2 and 6 have a fair second choice.

**Check before moving on.** "Why does `update()` skip your `__setitem__` in a `dict` subclass?" (the built-in method stores items directly)

**Assign.**

- **Easy:** The `LowerDict` "Your turn"; Practice Q10.
- **Core:** "Library report" (1 week). *Rubric (10): damaged lines with `try`/`except` (2), containers suitable and correct (3), two-key sort with a real tie (2), comprehensions (1), explanation (2).*
- **Stretch:** Practice Q13 (b) in a lab hour.

**Use.** Notes 4.13–4.15, Figure 4.9, "Which container when?" · Exam: Q10, Q12, Q13; preview Q7, Q8.
