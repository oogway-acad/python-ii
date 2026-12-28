# Unit 4: Data Structures, Functions and Collections — Teacher Guide

## At a glance
**Hours:** 5 (five 60-minute sessions). Sessions 1, 3 and 4 work best in the computer lab.

**Learning objectives**
1. Write list, nested list and dictionary comprehensions.
2. Explain and correct a mutable default argument.
3. Sort records by one or more keys, using stable sorting.
4. Use `namedtuple`, `deque`, `ChainMap`, `Counter`, `OrderedDict` and `defaultdict`.
5. Explain why subclassing `dict`, `list` or `str` can surprise you, and use the `User...` classes.
6. Choose the best container for a task and justify the choice.

**Hardest ideas**
- **The outer loop is last in a matrix but first in flattening** (4.2, Figure 4.3).
- **A default is made once, at the `def` line** (4.4, Figure 4.4).
- **In a two-pass sort, the most important key goes last** (4.6, Figure 4.5).

**Pacing: 15 topics in 5 hours is tight.** Equal time for each would be 20 minutes, with nothing left for practice. Use three levels:

| Level | Topics | What to do |
|---|---|---|
| Teach fully | 4.1, 4.2, 4.4, 4.6, 4.8, 4.10, 4.12, 4.13 | explain, run, practise |
| Teach quickly (5-10 min) | 4.3, 4.5, 4.7, 4.9 | one program and one question |
| Self-study | 4.11, 4.14, 4.15 | students read and answer "Check yourself"; you check in 3-5 min |

Good candidates to leave out of class as well: `transpose.py` (4.2), `_asdict()` and `defaults` (4.7), and the second half of `merit_list.py` (4.6). Self-study topics are still in the syllabus and can be examined: Q4 is about OrderedDict, and Q12 lets students choose any five classes. Tell the class this.

**Language tip:** keep these on the board. *Filter = leave items out.* *Flatten = make one plain list.* *Mutable = can be changed.* *Stable = ties keep their order.* *Factory = a function that makes a new value.*

## Session plan

### Session 1 (60 min, lab): Comprehensions (4.1, 4.2, 4.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Check yourself" questions | Before you start |
| 5-8 | Hook: the canteen owner's three questions; Figure 4.1 | The big picture |
| 8-18 | `clean_marks.py` with Figure 4.2; the table on the position of `if` | 4.1 |
| 18-23 | ConcepTest 1: vote, pair discussion, re-vote | 4.1 |
| 23-28 | "Your turn": prices with VAT | 4.1 |
| 28-40 | `matrix_flat.py`, then `flat_loop.py` beside it; show both together on the interactive page "A comprehension and its loop"; Figure 4.3; the `[[0] * 3] * 2` trap | 4.2 |
| 40-46 | "Your turn": the `week` list, in pairs | 4.2 |
| 46-55 | `menu_sale.py`; ask what happens if two items cost the same | 4.3 |
| 55-60 | Exit ticket, Session 1. Homework: `transpose.py`, and the 4.3 "Your turn" | |

### Session 2 (60 min): Defaults, variable arguments, sorting with a key (4.4, 4.5, 4.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.2 "Check yourself" Q1 | 4.2 |
| 5-17 | `lend_trap.py`: students predict `hari` before you run it. Figure 4.4 | 4.4 |
| 17-22 | ConcepTest 2 | 4.4 |
| 22-32 | `student_card.py`, then "Your turn": correct `count_vote()` | 4.4 |
| 32-40 | `merge_menus.py`; only the collect/unpack idea, as the rest is from Unit 2 | 4.5 |
| 40-55 | `sorted()` and `.sort()`; "Choosing a key" at the `>>>` prompt; the key table | 4.6 |
| 55-60 | Exit ticket, Session 2. Homework: `count_all()`; 4.6 "Check yourself" Q1 | |

### Session 3 (60 min, lab): Two-key sorts, namedtuple, deque (4.6, 4.7, 4.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.6 "Check yourself" Q1 | 4.6 |
| 5-18 | Human sort (see "Common sticking points"), then `merit_list.py` and Figure 4.5 | 4.6 |
| 18-23 | ConcepTest 3 | 4.6 |
| 23-30 | "Your turn": the `sales` list | 4.6 |
| 30-40 | `order_line.py`; then "Your turn": the topper | 4.7 |
| 40-50 | `token_queue.py` with Figure 4.6; the `pop_race.py` demo below | 4.8 |
| 50-55 | "Your turn": `d.appendleft(9)`, answer on paper | 4.8 |
| 55-60 | Exit ticket, Session 3. Self-study: 4.11 and its "Check yourself" | |

### Session 4 (60 min, lab): Counter, defaultdict, ChainMap, OrderedDict (4.10, 4.12, 4.9, 4.11)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.8 "Check yourself" Q1 | 4.8 |
| 5-17 | `best_seller.py`; "Your turn": letters of `pokhara` | 4.10 |
| 17-30 | `group_course.py` with Figure 4.8; "Your turn": group by first letter | 4.12 |
| 30-35 | ConcepTest 4 | 4.12 |
| 35-44 | `app_settings.py` with Figure 4.7; "Your turn": `del settings["theme"]` | 4.9 |
| 44-49 | Self-study check: 4.11 "Check yourself" Q2. Run `recent_items.py` only if the answers are weak | 4.11 |
| 49-55 | Practice Q5 and Q6, in pairs | Q5, Q6 |
| 55-60 | Exit ticket, Session 4. Self-study: 4.14 and 4.15 with "Check yourself" | |

### Session 5 (60 min): UserDict and unit review (4.13, 4.14, 4.15)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.12 "Check yourself" Q2 | 4.12 |
| 5-18 | `price_check.py`: run it and ask "Where is the error message?" Then Figure 4.9 | 4.13 |
| 18-23 | Self-study check: 4.14 "Check yourself" Q1, 4.15 "Check yourself" Q1 | 4.14, 4.15 |
| 23-43 | In-class activity: "Which container?" (see below) | Which container when? |
| 43-55 | Exam preview: Practice Q13 (a) and (c), then the marking points of Q7 and Q8 | Q13, Q7, Q8 |
| 55-60 | Exit ticket, Session 5; set the assignment | |

If you run late, move 4.5 and 4.9 to self-study. Do not cut the two-pass sort or the Session 5 activity. Q13 (b) is a good task for a separate lab hour.

## ConcepTests
All outputs checked on Python 3.12.

**ConcepTest 1.** What is printed?
```python
print([m if m >= 40 else 0 for m in [35, 78, 20]])
```
A. `[78]`  B. `[0, 78, 0]`  C. `[35, 78, 20]`  D. SyntaxError
**Answer: B.** A: thinks every `if` is a filter. C: thinks the front part only tests items and does not change them. D: thinks `if` may never stand before `for`; it may, with an `else`.

**ConcepTest 2.** What is printed?
```python
def add(x, box=[]):
    box.append(x)
    return box

a = add(1)
b = add(2, [])
c = add(3)
print(len(a), len(b), len(c))
```
A. `1 1 1`  B. `1 1 2`  C. `2 1 2`  D. `1 2 3`
**Answer: C.** A: thinks the default is a fresh list each time. B: knows the default is shared, but thinks `a` is a copy that stays as it was. D: thinks the list passed by the caller is shared too.

**ConcepTest 3.** A student wants the highest marks first, with ties from A to Z. What order does this code give?
```python
from operator import itemgetter
rows = [("Sita", 91), ("Gita", 91), ("Bal", 78), ("Om", 78)]
rows.sort(key=itemgetter(1), reverse=True)
rows.sort(key=itemgetter(0))
```
A. Gita, Sita, Bal, Om  B. Bal, Gita, Om, Sita  C. Sita, Gita, Bal, Om  D. Sita, Om, Gita, Bal
**Answer: B.** A: thinks the first sort decides the main order; this is what the student wanted. C: thinks the second sort has no effect on a sorted list. D: thinks `reverse=True` stays on for the next sort.

**ConcepTest 4.** What is printed?
```python
from collections import defaultdict
groups = defaultdict(list)
groups["BCA"].append("Sita")
if groups["BIT"]:
    print("BIT has students")
groups.get("BBA")
print(len(groups))
```
A. `1`  B. `2`  C. `3`  D. KeyError
**Answer: B.** A: thinks reading never changes a dictionary. C: thinks `get()` also adds the key. D: thinks a defaultdict behaves like a plain `dict`.

## In-class activity
**"Which container?"** (20 min, Session 5, groups of three, notes closed at first)

Write the eight cards on the board or give them on paper.

1. **Choose (6 min).** For each card the group writes one container and a reason of at most ten words.
2. **Defend (8 min).** Two groups compare. Where they differ, each must say what goes **wrong** with the other choice.
3. **Check (6 min).** Open the table "Which container when?" at the end of 4.15. Each group writes one line of code for cards 2 to 6.

| Card | Best choice | Tempting choice, and its problem |
|---|---|---|
| 1. One order: name, item, amount; never changes | `namedtuple` | plain tuple: the reader must remember positions |
| 2. Which item sold most? | `Counter` | `defaultdict(int)`: works, but you must rank it yourself |
| 3. The items each customer bought | `defaultdict(list)` | Counter: gives numbers, not the items |
| 4. The last two orders | `deque(maxlen=2)` | list: you must remove old items yourself |
| 5. Names of today's customers, no repeats | `set` | list: needs an `in` test each time |
| 6. Today's special price if there is one, otherwise the normal price | `ChainMap` | a merged dictionary: also works, but it is a copy |
| 7. The last three **different** items viewed | `OrderedDict` | `deque(maxlen=3)`: keeps repeats |
| 8. A price list that refuses negative prices | `UserDict` subclass | `dict` subclass: `update()` skips the test |

Accept another choice if the reason is good. For cards 2 and 6 the second choice is a fair answer. Lines for cards 2 to 6:

```python
# cards.py - cards 2 to 6 on the same small day
from collections import ChainMap, Counter, defaultdict, deque, namedtuple

Order = namedtuple("Order", ["name", "item", "amount"])
day = [Order("Sita", "momo", 180), Order("Hari", "tea", 35),
       Order("Hari", "momo", 180), Order("Gita", "lassi", 90)]

print(Counter([o.item for o in day]).most_common(1))           # card 2
items_by_name = defaultdict(list)                              # card 3
for o in day:
    items_by_name[o.name].append(o.item)
print(dict(items_by_name))
print([o.item for o in deque(day, maxlen=2)])                  # card 4
print(sorted({o.name for o in day}))                           # card 5
print(ChainMap({"tea": 30}, {"tea": 35, "momo": 180})["tea"])  # card 6
```

```text
[('momo', 2)]
{'Sita': ['momo'], 'Hari': ['tea', 'momo'], 'Gita': ['lassi']}
['momo', 'lassi']
['Gita', 'Hari', 'Sita']
30
```

## Exit ticket
**Session 1**
1. Write a comprehension that keeps only the even numbers of `nums`. *(`[n for n in nums if n % 2 == 0]`)*
2. Which loop is written first when you flatten? *(the outer one)*

**Session 2**
1. When does Python create a default value? *(once, when the `def` line runs)*
2. What does `names.sort()` return? *(`None`)*

**Session 3**
1. You want course A to Z and, inside each course, name A to Z, in two passes. Which do you sort by first? *(name)*
2. Which deque method serves the first customer in the queue? *(`popleft()`)*

**Session 4**
1. `c` is a Counter and `d` is a `defaultdict(int)`. Both are empty. After `c["x"]` and `d["x"]`, which one contains `"x"`? *(only `d`)*
2. In `ChainMap(user, defaults)`, which dictionary receives a new value? *(`user`)*

**Session 5**
1. Why does `update()` skip your `__setitem__` in a `dict` subclass? *(the built-in method stores items directly)*
2. Name one container you would use in your own project, and why.

## Common sticking points
- **Comprehensions look backwards.** Let students write the loop first, then move the pieces: the `append()` value goes to the front, and the `for` and `if` lines follow in the same order. Put `flat_loop.py` beside its one-line form and draw arrows.
- **"Is the one-line form always better?"** No. If a student cannot read it aloud in one breath, a loop is better (4.1).
- **The shared default.** Put one real notebook on your desk: that is the `def` line. Two students who bring no notebook must write in it, so each sees the other's work. With `None`, you hand out a new notebook at each call.
- **Two-pass sort.** *Human sort:* six students hold a name and a mark, with two pairs of equal marks. They line up by name, then by marks, and students with equal marks must not pass each other. Ask the class what would happen in the other order.
- **`top = marks.sort()` gives `None`.** Say: "`sorted()` gives you a photo of the new order. `.sort()` moves the furniture and gives you nothing."
- **"Why not always use a list?"** Show the cost of `pop(0)`:

  ```python
  # pop_race.py - empty a list and a deque from the front
  from collections import deque
  from time import perf_counter

  for kind in (list, deque):
      line = kind(range(200_000))
      start = perf_counter()
      while line:
          if kind is list:
              line.pop(0)
          else:
              line.popleft()
      print(kind.__name__, round(perf_counter() - start, 2), "seconds")
  ```

  ```text
  list 3.32 seconds
  deque 0.01 seconds
  ```

  Your times will differ; a second run here gave 3.8 seconds for the list. On a slow lab PC, try `50_000` first. `perf_counter()` is a precise clock and is not in this unit's notes; show it, do not teach it.
- **`defaultdict(list())` or `defaultdict(0)`.** The container needs the recipe, not one cooked plate, because it must make a new plate for each key.
- **"Why learn OrderedDict if `dict` keeps order?"** Students will meet it in older code. Its remaining uses are in the table of 4.11.
- **`price_check.py` prints no error.** This silence *is* the lesson: the rule exists, but nobody calls it. Compare a guard at the front gate while goods come in by the back gate (Figure 4.9).

## Assignment idea
**"Library report"** (take-home or lab, 1 week)
Write `library_report.py`. It holds at least 12 loans as lines of text, `student,course,book,days`, two of them damaged. The program skips damaged lines with a message and stores each good loan as a namedtuple. It prints: the two most borrowed books; the students of each course, without repeats; all loans by days from high to low, with ties by name from A to Z; and the last three loans.
- Use at least three classes from `collections` and at least two comprehensions.
- In 60-100 words: justify two of your containers, and name one you rejected.

**Rubric (10 marks):** damaged lines handled with `try`/`except` (2); suitable containers, used correctly (3); two-key sort correct, shown with a real tie (2); comprehensions clear and correct (1); explanation (2).
