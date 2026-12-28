# Unit 8: Regular Expressions, Threads and Django Overview

## Learning objectives
By the end of this unit you will be able to:

1. Write patterns with character classes, special characters, quantifiers and groups. *(Apply)*
2. Choose between `match()`, `search()`, `fullmatch()`, `findall()`, `split()` and `sub()` for a task. *(Analyse, Evaluate)*
3. Check dates and emails with a pattern, and explain what the pattern cannot check. *(Apply, Evaluate)*
4. Create threads with `target=` and as a subclass, and explain `start()`, `run()` and `join()`. *(Apply)*
5. Explain when threads save time in Python and when they do not. *(Understand, Analyse)*
6. Find a race condition and correct it with a lock. *(Analyse, Apply)*
7. Describe the life cycle of a thread. *(Understand)*
8. Explain MVT and the path of a request, and make a one-page Django site. *(Understand, Apply)*

## Before you start
You should already know:

- Escape sequences and raw strings, `r"..."` (Python I, Units 2 and 7).
- String methods such as `split()` and `replace()` (Unit 1).
- Classes, inheritance, `super()` and `global` (Unit 2).
- `try`/`except` and `with` (Unit 3).

::: check
1. What does `"a, b;c".split(", ")` return?
2. How many characters are in `"\n"`, and how many in `r"\n"`?
3. In a subclass, what does `super().__init__()` do?
:::

## The big picture
The college office has a long file of messages from students. Somewhere inside are phone numbers, dates and amounts. The office wants to pull them out, send a reply to every student without waiting for each one in turn, and later show the results on a web page.

**Regular expressions** find and change text by its shape. **Threads** let one program wait for several things at once. **Django** builds websites in Python. This unit gives only a first look at Django.

```mermaid
%% caption: Figure 8.1 — Concept map of Unit 8
mindmap
  root((Unit 8))
    Regular expressions
      Patterns
      split and sub
      match and search
      findall
    Threads
      Thread class
      Many threads
      Lock
      Life cycle
    Django
      MVT
      URL and view
      runserver
```

## 8.1 Split
A student types an order: `momo, tea;chowmein ,  lassi`. The items are separated by commas *or* semicolons, with any number of spaces. `"...".split(",")` can cut at one fixed separator only. How do you say "a comma or a semicolon, with spaces if there are any"?

::: definition
A **regular expression** (**regex**) is a pattern: a short text that describes the *shape* of other text.

A **match** is a piece of text that fits the pattern.

**`re`** is the standard-library module for regular expressions.

**`re.split(pattern, text)`** cuts `text` at every match of `pattern` and returns the pieces as a list.
:::

Four small parts are enough to begin:

| Part | Matches | Topic |
|---|---|---|
| `a` or `,` | that character itself | – |
| `[,;]` | **one** character: a comma or a semicolon | 8.5 |
| `\s` | one whitespace character: space, tab or newline | 8.2 |
| `*` / `+` | the part before it, zero or more times / one or more times | 8.3 |

```python
>>> import re
>>> order = "momo, tea;chowmein ,  lassi"
>>> order.split(",")
['momo', ' tea;chowmein ', '  lassi']
>>> re.split(r"\s*[,;]\s*", order)
['momo', 'tea', 'chowmein', 'lassi']
```

Read the pattern from left to right:

```mermaid
%% caption: Figure 8.2 — Reading a pattern piece by piece
flowchart LR
  A["\s* : spaces, or none"] --> B["[,;] : one comma or semicolon"] --> C["\s* : spaces, or none"]
```

### Why the r before the quotes?
Both Python strings and regexes use the backslash. In a normal string, `"\b"` is one character (backspace), so the regex never sees your `\b` (a word boundary, topic 8.5). In a **raw string**, `r"\b"`, the backslash stays (Python I, Unit 7). Write **every** pattern as a raw string.

### Three details
- `maxsplit=1` cuts only once, at the first match.
- If the pattern is in round brackets, the separators are kept in the list.
- A separator at the start or end of the text gives an empty string `''` there.

```python
>>> re.split(r":\s*", "Note: call at 10:30", maxsplit=1)
['Note', 'call at 10:30']
>>> re.split(r"([+-])", "500+20-35")
['500', '+', '20', '-', '35']
>>> re.split(r",", "momo,tea,")
['momo', 'tea', '']
```

::: {.example title="Cleaning a typed list of names"}
```python
# guests.py - names typed with mixed separators
import re

typed = "Sita / Ram,Gita ;  Hari, "
names = [n for n in re.split(r"\s*[,;/]\s*", typed) if n]
print(names)
print(len(names), "guests")
```

```text
['Sita', 'Ram', 'Gita', 'Hari']
4 guests
```

1. **Separators:** comma, semicolon or slash, so the class is `[,;/]`.
2. **Spaces** around them belong to the separator: `\s*` on both sides.
3. **The last comma** leaves `''` at the end. The `if n` removes it, because an empty string counts as false.
:::

::: try
Split `"9:00-11:30 - Lab 2"` into `['9:00', '11:30', 'Lab 2']`. Step 1: the separator is a hyphen. Step 2: allow spaces on both sides of it.
:::

::: misconception
"`[, ]` means a comma followed by a space." Square brackets always match **one** character from the list. `re.split(r"[, ]", "a, b")` gives `['a', '', 'b']`: it cuts at the comma *and* at the space. For a comma with optional spaces, write `,\s*`.
:::

::: keyidea
`re.split()` cuts text at a *pattern*, not at one fixed separator; write every pattern as a raw string.
:::

::: check
1. When is the ordinary `text.split(",")` the better choice?
2. What does `re.split(r"\s+", "a  b c")` return?
3. Why does `re.split(r",", ",tea")` return two items?
:::

## 8.2 Working with special characters, dates, emails
You want to find the price `12.50`. You write the pattern `12.50`, and it also accepts `12x50`. Why?

::: definition
A **special character** (**metacharacter**) is a character that has its own meaning in a pattern: `. ^ $ * + ? { } [ ] ( ) \ |`.

To **escape** a special character is to put a backslash before it, so that it means itself: `\.` is a real dot.

**`re.fullmatch(pattern, text)`** checks whether the **whole** text fits the pattern. It returns a **match object** (counts as true) if it does, and `None` (counts as false) if not.
:::

| Part | Matches |
|---|---|
| `.` | any one character except a newline |
| `\d` / `\D` | one digit / one character that is not a digit |
| `\w` / `\W` | one letter, digit or underscore / anything else |
| `\s` / `\S` | one whitespace character / anything else |
| `^` / `$` | a *position*: the start / the end of the text |

The bar `|` means "or": `cash|card` fits either word. Some programs check a whole text with `^...$`, but `$` also accepts one newline at the end, so `fullmatch()` is stricter.

```python
>>> import re
>>> bool(re.fullmatch(r"12.50", "12x50"))
True
>>> bool(re.fullmatch(r"12\.50", "12x50"))
False
>>> re.fullmatch(r"cash|card", "card")
<re.Match object; span=(0, 4), match='card'>
>>> print(re.fullmatch(r"cash|card", "cards"))
None
```

### Dates
A date such as `2026-12-15` is four digits, a hyphen, two digits, a hyphen, two digits: `\d\d\d\d-\d\d-\d\d`. This checks only the *shape*. `2026-99-99` has the right shape too.

To check that the day exists, use the standard module **`datetime`**. `datetime.strptime(text, "%Y-%m-%d")` converts text to a date, where `%Y`, `%m` and `%d` stand for year, month and day. An impossible date raises a ValueError.

::: {.example title="A date check in two steps"}
```python
# date_check.py - first the shape, then the calendar
import re
from datetime import datetime

def is_date(text):
    if not re.fullmatch(r"\d\d\d\d-\d\d-\d\d", text):
        return False                       # wrong shape
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        return False                       # no such day
    return True

for text in ["2026-12-15", "15/12/2026", "2026-99-99", "2026-02-30"]:
    shape = bool(re.fullmatch(r"\d\d\d\d-\d\d-\d\d", text))
    print(f"{text}  shape: {shape!s:<5}  real date: {is_date(text)}")
```

```text
2026-12-15  shape: True   real date: True
15/12/2026  shape: False  real date: False
2026-99-99  shape: True   real date: False
2026-02-30  shape: True   real date: False
```

1. **The pattern** rejects text of the wrong shape.
2. **`strptime()`** knows the number of days in each month.
3. **Both are useful:** `strptime()` alone would also accept `2026-2-3`. (`!s` in the f-string turns True into text, so that `<5` sets its width.)
:::

```mermaid
%% caption: Figure 8.3 — The two steps of is_date()
flowchart LR
  T[Text] --> P{Shape fits?}
  P -->|No| F[False]
  P -->|Yes| D{strptime works?}
  D -->|No| F
  D -->|Yes| OK[True]
```

`datetime` knows only the AD (Gregorian) calendar. Some Bikram Sambat months have 32 days, so do not check BS dates with it.

### Emails
A simple pattern is `[\w.+-]+@[\w.-]+\.\w+`:

| Part | Meaning |
|---|---|
| `[\w.+-]+` | one or more letters, digits, `_`, `.`, `+` or `-` |
| `@` | an at sign |
| `[\w.-]+` | the start of the domain, such as `college.edu` |
| `\.\w+` | a real dot and a last part, such as `np` |

```python
>>> email = r"[\w.+-]+@[\w.-]+\.\w+"
>>> bool(re.fullmatch(email, "sita.rai@college.edu.np"))
True
>>> bool(re.fullmatch(email, "sita.rai@college"))
False
>>> bool(re.fullmatch(email, "sita..@college..np"))
True
```

The last address is wrong, but it passes. A pattern is only a **rough check** that catches typing mistakes. Only a confirmation message shows that the address exists.

::: try
A roll number looks like `BT-101-07`: two capital letters, three digits, two digits, with hyphens. Write a pattern and test it with `BT-101-07` and `bt-101-7`. Step 1: `[A-Z]` is one capital letter. Step 2: continue with `\d`.
:::

::: misconception
"The text fits the pattern, so the data is correct." A pattern checks shape, not truth. `nobody@nowhere.np` fits the email pattern.
:::

::: keyidea
Escape a special character to use it as itself; a pattern checks the shape of a date or email, so check the real value in another way.
:::

::: check
1. Which of these does `r"Rs. 50"` accept in full: `Rs. 50`, `Rsx 50`, `Rs 50`?
2. Why does `is_date()` need `try`/`except`?
3. Write a pattern for a price such as `35.00`: two digits, a real dot, two digits.
:::

## 8.3 Quantifiers
`\d\d\d\d\d\d\d\d\d\d` for a mobile number is hard to read and easy to miscount. And how do you write "one or more digits", when you do not know how many?

::: definition
A **quantifier** says how many times the part *just before it* may repeat.

A **greedy** quantifier takes as much text as it can. A **lazy** quantifier, with an extra `?` after it, takes as little as it can.
:::

| Quantifier | Repeats | Example | Fits | Does not fit |
|---|---|---|---|---|
| `?` | 0 or 1 | `plates?` | `plate`, `plates` | `platess` |
| `*` | 0 or more | `\d*` | (empty), `7`, `700` | `7a` |
| `+` | 1 or more | `\d+` | `7`, `700` | (empty) |
| `{4}` | exactly 4 | `\d{4}` | `2026` | `202` |
| `{1,2}` | 1 to 2 | `\d{1,2}` | `5`, `15` | `155` |
| `{3,}` | 3 or more | `\d{3,}` | `977`, `9770` | `97` |

Never put a space inside the braces: `{1, 2}` is not read as a quantifier.

The date pattern becomes `\d{4}-\d{2}-\d{2}`. A Nepali mobile number has ten digits and usually starts with 97 or 98: `9[78]\d{8}`.

::: {.example title="Checking mobile numbers"}
The numbers are invented.

```python
# mobile.py - 10 digits that start with 97 or 98, +977 optional
import re

pattern = r"(\+977-?)?9[78]\d{8}"
for number in ["9841000002", "+977-9800000001", "984100000", "9541000002"]:
    result = "ok" if re.fullmatch(pattern, number) else "wrong"
    print(f"{number:<16}{result}")
```

```text
9841000002      ok
+977-9800000001 ok
984100000       wrong
9541000002      wrong
```

1. **`9[78]`** is a 9, then a 7 or an 8. **`\d{8}`** is eight more digits: 2 + 8 = 10.
2. **`\+977-?`** is the country code. The `+` is escaped; the hyphen is optional.
3. **The round brackets** make the country code one unit, so the `?` after them makes *all* of it optional.
:::

### Greedy and lazy
`re.findall(pattern, text)` returns a list of all matches (more in 8.4). Find the quoted words:

```python
>>> import re
>>> text = 'Order "momo" and "tea" now'
>>> re.findall(r'".*"', text)
['"momo" and "tea"']
>>> re.findall(r'".*?"', text)
['"momo"', '"tea"']
>>> re.findall(r'"[^"]*"', text)
['"momo"', '"tea"']
```

The greedy `.*` runs as far as it can, so the match ends at the *last* quote. The lazy `.*?` stops at the *first* quote that lets the pattern fit. The third pattern says it directly: `[^"]` is "any character except a quote".

```mermaid
%% caption: Figure 8.4 — Where greedy and lazy quantifiers stop
flowchart LR
  Q1["first quote"] --> G["greedy .*"] -->|"goes on to"| L["last quote"]
  Q1 --> Z["lazy .*?"] -->|"stops at"| N["next quote"]
```

::: {.interactive file="regex-tester.html"}
In `Order "momo" and "tea" now`, the greedy `".*"` starts at the first quote. Predict how many characters `.*` takes at first, and how many it must give back before the last quote fits. Step through it on the page, then choose the lazy example and compare. The page also works for the other functions of this unit.
:::

::: try
Write a pattern for a price: `Rs`, an optional dot, an optional space, then one or more digits. It must fit `Rs 450`, `Rs.450` and `Rs450`. Step 1: `Rs\.?` covers the optional dot. Complete it.
:::

::: misconception
"`*` means 'anything', as in `*.txt`." That is the file-search language of Windows. In a regex, `*` only repeats the part before it. "Anything" is `.*`. A pattern that starts with `*` gives the error `nothing to repeat at position 0`.
:::

::: keyidea
A quantifier repeats only the part just before it, and it is greedy unless you add `?`.
:::

::: check
1. What does `ha+` fit: `haaa`, `haha`, or both?
2. Which strings does `\d{2,3}` fit in full: `7`, `77`, `777`, `7777`?
3. `<.+>` is used to find `<b>` in `<b>hi</b>`. What is found, and how do you correct it?
:::

## 8.4 Match and findall
You have the line `Ram: 78, Sita: 85, Gita: 91`. Sometimes you want to know whether it *starts* correctly; sometimes you want *every* mark in it.

::: definition
**`re.match(pattern, text)`** looks for the pattern only at the **start** of the text. It returns a match object or `None`.

**`re.findall(pattern, text)`** returns a **list** of all matches in the text, from left to right.

A **group** is a part of the pattern in round brackets. The text that it matched can be read separately.
:::

### The match object

| Method | Returns |
|---|---|
| `m.group()` | the whole match |
| `m.group(1)`, `m.group(2)` | the text of group 1, group 2 |
| `m.groups()` | the texts of all groups, as a tuple |
| `m.start()`, `m.end()` | index of the first character, and the index after the last |
| `m.span()` | both, as a tuple |

```python
>>> import re
>>> m = re.match(r"(\w+): (\d+)", "Ram: 78, Sita: 85")
>>> m.group()
'Ram: 78'
>>> m.group(1), m.group(2)
('Ram', '78')
>>> m.span()
(0, 7)
>>> print(re.match(r"\d+", "Ram: 78"))
None
```

The last call finds nothing, although there is a number, because the text does not *start* with a digit. Groups are always strings: write `int(m.group(2))` before you calculate.

**Always test for `None` first.** Calling `.group()` on `None` gives `AttributeError: 'NoneType' object has no attribute 'group'`, the most common regex error.

### What findall() returns
The result depends on the groups in the pattern:

| Groups in pattern | `findall()` returns a list of |
|---|---|
| none | whole matches (strings) |
| one | the text of that group (strings) |
| two or more | tuples, one item for each group |

```python
>>> line = "Ram: 78, Sita: 85, Gita: 91"
>>> re.findall(r"\w+: \d+", line)
['Ram: 78', 'Sita: 85', 'Gita: 91']
>>> re.findall(r"\w+: (\d+)", line)
['78', '85', '91']
>>> re.findall(r"(\w+): (\d+)", line)
[('Ram', '78'), ('Sita', '85'), ('Gita', '91')]
```

If nothing is found, the result is an empty list, not `None`.

::: {.example title="Average and topper from one line"}
```python
# marks_line.py - groups give (name, mark) pairs
import re

line = "Ram: 78, Sita: 85, Gita: 91"
pairs = re.findall(r"(\w+): (\d+)", line)
marks = {name: int(mark) for name, mark in pairs}
print(marks)
print(f"Average: {sum(marks.values()) / len(marks):.2f}")
print("Topper:", max(marks, key=marks.get))
```

```text
{'Ram': 78, 'Sita': 85, 'Gita': 91}
Average: 84.67
Topper: Gita
```

1. **Two groups** give a list of tuples, ready for a dictionary comprehension (Unit 4).
2. **`int(mark)`** is needed, because a match is text.
3. **Check:** 78 + 85 + 91 = 254, and 254 / 3 = 84.67.
:::

::: try
From `"momo x2, tea x3, lassi x1"`, make the dictionary `{'momo': 2, 'tea': 3, 'lassi': 1}`. Step 1: one pair is `(\w+) x(\d+)`. Step 2: use `findall()` and a dictionary comprehension.
:::

::: misconception
"Brackets only group; they do not change the result of `findall()`." They do:

```python
>>> re.findall(r"(98|97)\d{8}", "Call 9841000002")
['98']
>>> re.findall(r"(?:98|97)\d{8}", "Call 9841000002")
['9841000002']
```

With one group you get only the group. `(?:...)` is a **non-capturing group**: it groups, but `findall()` ignores it.
:::

::: keyidea
`match()` looks only at the start and gives a match object or `None`; `findall()` gives a list, and groups decide what is in it.
:::

::: check
1. What does `re.findall(r"\d", "Room 12")` return? And with `\d+`?
2. What do `re.match(r"tea", "tea and momo")` and `re.match(r"momo", "tea and momo")` return?
3. How many items has each tuple from `re.findall(r"(\d+)-(\d+)-(\d+)", text)`?
:::

## 8.5 Character sequences and substitute
A notice on the board shows students' full phone numbers. Before it goes online, the middle digits must be hidden. `replace()` cannot help: every number is different.

::: definition
A **character class** (character set) is a list of characters in square brackets. It matches **one** character from the list.

A **character sequence** is a row of such parts, one after another, that matches a piece of text in the same order.

**`re.sub(pattern, replacement, text)`** returns a new string in which every match is **substituted** (replaced).
:::

| Class | Matches one |
|---|---|
| `[aeiou]` | small vowel |
| `[a-z]`, `[A-Z]`, `[0-9]` | character in the range |
| `[^0-9]` | character that is **not** a digit: `^` first means "not" |
| `[.+]` | dot or plus: most special characters are ordinary here |

A hyphen makes a range, so put a real hyphen last: `[\w.-]`.

**`\b`** is a **word boundary**, the position between a word character (`\w`) and anything else. `\btea\b` finds `tea` but not the `tea` in `teacher`.

**Nepali text.** `\d` also fits the Devanagari digits `०` to `९`; write `[0-9]` if you want only `0` to `9`. `\w` does not fit vowel signs such as `े`, so `\w+` cuts the word `नेपाल` into pieces. For such words use `[ऀ-ॿ]+`, the whole Devanagari range. It includes the digits and the full stop `।`, so a word at the end of a sentence keeps its `।`.

### Substituting

```python
>>> import re
>>> re.sub(r"\s+", " ", "Dear   sir,  hello")
'Dear sir, hello'
>>> re.sub(r"\btea\b", "coffee", "The teacher likes tea")
'The teacher likes coffee'
>>> re.sub(r"[aeiou]", "*", "momo", count=1)
'm*mo'
>>> re.sub(r"tea", "coffee", "Tea or tea", flags=re.IGNORECASE)
'coffee or coffee'
```

`count=1` replaces only the first match. The **flag** `re.IGNORECASE` (a setting for the search) treats capital and small letters as the same.

In the replacement, **`\1`** means "the text of group 1", `\2` group 2, and so on. This lets you keep or reorder parts of the match.

::: {.example title="Making a notice ready for the web"}
```python
# notice.py - hide phone numbers and turn dates around
import re

notice = "Call Sita 9841000002 or Ram 9800000001 by 2026-12-30."
hidden = re.sub(r"\b(9[78])\d{6}(\d{2})\b", r"\1******\2", notice)
print(hidden)
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", hidden))
```

```text
Call Sita 98******02 or Ram 98******01 by 2026-12-30.
Call Sita 98******02 or Ram 98******01 by 30/12/2026.
```

1. **Group** the parts to keep: the first two and the last two digits.
2. **The middle six digits** are matched but not grouped, so they disappear.
3. **`\b` on both sides** stops the pattern from fitting inside a longer number. So `+9779841000002`, without a hyphen, is not hidden either: read the result before you publish it.
4. **For the date**, the groups are year (1), month (2) and day (3); the replacement writes them as 3, 2, 1.
:::

```mermaid
%% caption: Figure 8.5 — Groups and the replacement in notice.py
flowchart LR
  A["98 : group 1"] --> R1["98"]
  B["410000 : no group"] --> R2["******"]
  C["02 : group 2"] --> R3["02"]
```

::: try
Turn `"Rai, Sita"` into `"Sita Rai"` with one `re.sub()`. Step 1: the pattern is `(\w+), (\w+)`. Step 2: write the replacement with `\1` and `\2`.
:::

::: misconception
"`re.sub()` changes my string." Strings never change. `re.sub(r"\s+", " ", text)` on its own line has no effect; store the result: `text = re.sub(r"\s+", " ", text)`. A second trap: `"\1"` without `r` is a control character, not group 1.
:::

::: keyidea
A class in square brackets matches one character; `re.sub()` returns a new string, and `\1`, `\2` put groups back into it.
:::

::: check
1. What is the difference between `^` in `^[0-9]` and in `[^0-9]`?
2. Write one `re.sub()` that removes everything except digits from `"984-100 0002"`.
3. Why would `re.sub(r"tea", "coffee", "teacher")` surprise you? Correct it.
:::

## 8.6 Search method
The message is `Dear sir, I paid Rs 4500 today.` The amount is neither at the start nor the whole text. You want the first place where it appears.

::: definition
**`re.search(pattern, text)`** goes through the text from left to right and returns a match object for the **first** match, wherever it is, or `None`.
:::

```python
>>> import re
>>> text = "Dear sir, I paid Rs 4500 today."
>>> print(re.match(r"Rs (\d+)", text))
None
>>> m = re.search(r"Rs (\d+)", text)
>>> m.group(1), m.start()
('4500', 17)
```

| Function | Where it looks | Returns |
|---|---|---|
| `re.match()` | start of the text only | match object or `None` |
| `re.fullmatch()` | the whole text must fit | match object or `None` |
| `re.search()` | first place anywhere | match object or `None` |
| `re.findall()` | every place | list |
| `re.split()` | cuts at every match | list |
| `re.sub()` | replaces every match | new string |

Python 3.15 adds the name `re.prefixmatch()` for `re.match()`, because it says more clearly what the function does. `re.match()` still works.

```mermaid
%% caption: Figure 8.6 — Choosing a function of the re module
flowchart TD
  A{What do you need?} -->|Check an input| B[fullmatch]
  A -->|First place in a text| C[search]
  A -->|All places| D[findall]
  A -->|Change the text| E[sub]
  A -->|Cut the text| F[split]
  A -->|Check the start| G[match]
```

### Using one pattern many times
`re.compile(pattern)` returns a **pattern object** with the same functions as methods. It gives the pattern a name and keeps long programs readable.

::: {.example title="Reading payment messages"}
```python
# payments.py - find the amount and the date in each message
import re

AMOUNT = re.compile(r"Rs\.? ?(\d[\d,]*)")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")

messages = ["Dear sir, I paid Rs 4500 on 2026-12-10.",
            "2026-12-11: hostel fee Rs.12,000 sent",
            "Please tell me the exam fee."]
total = 0
for msg in messages:
    amount = AMOUNT.search(msg)
    date = DATE.search(msg)
    if amount and date:
        rupees = int(amount.group(1).replace(",", ""))
        total += rupees
        print(date.group(), rupees)
    else:
        print("Check by hand:", msg)
print("Total: Rs", total)
```

```text
2026-12-10 4500
2026-12-11 12000
Check by hand: Please tell me the exam fee.
Total: Rs 16500
```

1. **Two patterns**, because the date and the amount come in different orders.
2. **`search()`**, because each can be anywhere in the message.
3. **`[\d,]*`** allows commas, because people write `Rs 12,000`. With `\d+` the match would stop at 12, without any warning. `replace()` removes the commas for `int()`.
4. **`if amount and date`** protects `.group()` from `None`. A message with no amount or no date goes to a person. Other surprises still pass: paise (`Rs 450.50` counts as 450) or a second amount in one message. Test with real messages.
:::

::: try
Print the room number from `"Lab moved to Room 204 today"`, or `No room` if there is none. Step 1: `m = re.search(r"Room (\d+)", text)`. Step 2: test `m`.
:::

::: misconception
"`re.search(r"\d{10}", text)` checks a phone number." It accepts any text that *contains* ten digits, even `abc98410000021234`. To check an input, use `fullmatch()`; to find something inside a text, use `search()`.
:::

::: keyidea
`search()` finds the first match anywhere; test the result for `None` before you call `.group()`.
:::

::: check
1. Which function would you use to check a password rule "only letters and digits", and why?
2. `re.search(r"\d+", "Room 12, floor 3").group()` gives what? Why not `3`?
3. What would `payments.py` do with the third message if the `if` test were missing?
:::

## 8.7 Class and threads
The canteen cook puts momo on the stove. He does not stand and stare for ten minutes; he takes the next order while the momo steams. Can a program do that?

::: definition
A **process** is a running program with its own memory.

A **thread** is one line of execution inside a process: it runs its own statements, one after another. All threads of a process share its memory.

The **main thread** is the thread that every Python program starts with.

**`threading.Thread`** is the standard-library class for making more threads. Each thread is an object of this class.
:::

There are two ways to say what the new thread should do.

### Way 1: give it a function

```python
# kitchen.py - cook in a second thread
import threading
import time

def cook(dish, seconds):
    time.sleep(seconds)              # wait, like the momo on the stove
    print("Ready:", dish)

t = threading.Thread(target=cook, args=("momo", 1))
t.start()
print("Main: taking the next order")
t.join()
print("Main: serving")
```

```text
Main: taking the next order
Ready: momo
Main: serving
```

- **`target=`** is the function, without brackets, as with `command=` in Unit 5.
- **`args=`** is a tuple of its arguments. For one argument write the comma: `args=("momo",)`.
- **`time.sleep(1)`** makes the thread that calls it wait for one second.
- **`start()`** starts the new thread and returns at once, so the main thread goes on.
- **`join()`** makes the *calling* thread wait until `t` has finished.

```mermaid
%% caption: Figure 8.7 — Two threads in kitchen.py
sequenceDiagram
  participant M as Main thread
  participant T as Thread t
  M->>T: start()
  M->>M: print next order
  Note over M: join() waits
  T->>T: sleep 1 s, print Ready
  T-->>M: finished
  M->>M: print serving
```

### Way 2: write a subclass
Inherit from `Thread` and put the work in a method called **`run()`**. The object can keep its own data, including a result.

::: {.example title="A thread class that stores its result"}
```python
# bill_thread.py - a thread as a subclass of Thread
import threading

class BillThread(threading.Thread):
    def __init__(self, amounts):
        super().__init__()           # let Thread prepare itself
        self.amounts = amounts
        self.total = 0

    def run(self):                   # start() calls this
        self.total = sum(self.amounts)

t = BillThread([150, 120, 35])
t.start()
t.join()
print("Total: Rs", t.total)
```

```text
Total: Rs 305
```

1. **`super().__init__()`** must be called; put it first, as a habit. Without it, `start()` raises `RuntimeError: thread.__init__() not called`.
2. **`run()`** has no parameters except `self`; the data comes from attributes.
3. **Read the result after `join()`.** Before that, the total may not be ready. A value returned by `run()` is lost, so store it in an attribute.
:::

| Criterion | `target=` | Subclass with `run()` |
|---|---|---|
| Work is in | a function | a method |
| Data comes from | `args=` | attributes |
| Result | must be stored in shared data | an attribute, such as `t.total` |
| Best for | short, simple jobs | jobs with their own data |

### start() and run()
You write `run()`, but you call `start()`:

```python
# start_run.py - who runs the work?
import threading

def show():
    print("Running in", threading.current_thread().name)

t = threading.Thread(target=show, name="Worker")
t.run()
t = threading.Thread(target=show, name="Worker")
t.start()
t.join()
```

```text
Running in MainThread
Running in Worker
```

`run()` is an ordinary method call: the *main* thread does the work and no new thread is made. `start()` makes the new thread, and that thread calls `run()`.

::: try
Write a class `SmsThread` that takes a phone number, waits 0.5 s in `run()`, and then prints `Sent to 9800000001`. Start one and join it. Step 1: `__init__` calls `super().__init__()` and stores the number.
:::

::: misconception
"`threading.Thread(target=cook("momo", 1))` starts the cooking in a thread." The brackets call `cook` at once, in the main thread, and pass its result, `None`, as the target. Write `target=cook, args=("momo", 1)`.
:::

::: keyidea
Put the work in a function or in `run()`, call `start()` to run it in a new thread, and `join()` to wait for it.
:::

::: check
1. What would `kitchen.py` print if `t.join()` were removed? (Python waits for normal threads before the program ends.)
2. Why must `bill_thread.py` read `t.total` after `join()`?
3. A student calls `t.run()` and says "threads are not faster". Explain.
:::

## 8.8 Multi-threading
A program must collect notices from three websites. Each reply takes a few seconds, and almost all of that time is *waiting*. Must the third site wait for the first?

::: definition
**Multi-threading** is running several threads in one process at the same time.

**Concurrency** means that several jobs are in progress together, although they may take turns. **Parallelism** means that they really run at the same moment on different processor cores.

An **I/O-bound** job spends most of its time waiting for input or output (network, files, users). A **CPU-bound** job spends it calculating.
:::

::: {.example title="Three slow websites"}
`time.sleep()` stands for the wait for a network reply.

```python
# notices.py - one by one, then with one thread for each site
import threading
import time

SITES = {"exam": 3, "library": 2, "hostel": 1}     # seconds to reply

def fetch(site):
    time.sleep(SITES[site])
    print("  got", site)

print("One by one")
begin = time.perf_counter()
for site in SITES:
    fetch(site)
print(f"  {time.perf_counter() - begin:.0f} seconds")

print("With threads")
begin = time.perf_counter()
threads = [threading.Thread(target=fetch, args=(site,)) for site in SITES]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"  {time.perf_counter() - begin:.0f} seconds")
```

```text
One by one
  got exam
  got library
  got hostel
  6 seconds
With threads
  got hostel
  got library
  got exam
  3 seconds
```

1. **One by one:** 3 + 2 + 1 = 6 seconds.
2. **With threads** the waits overlap, so the total is only the longest wait, 3 seconds.
3. **Start all, then join all.** With `start()` and `join()` in the same loop, each thread would finish before the next began: 6 seconds again.
4. **`time.perf_counter()`** is an exact clock; subtract two readings to get the time between them.
:::

The shortest wait finished first. If the waits were equal, the order could differ from run to run. Never write a program that depends on the order of its threads.

### The GIL
If threads are so good, can two threads calculate twice as fast? On the standard Python, no.

::: definition
The **GIL** (global interpreter lock) is a rule inside standard Python: only one thread runs Python code at any moment.
:::

A thread that waits (for a network, a file or `sleep()`) gives up the GIL, so others can run. A thread that calculates needs the GIL all the time, so two of them only take turns.

| Job | Example | Do threads save time? |
|---|---|---|
| I/O-bound | downloads, files, messages | yes: the waits overlap |
| CPU-bound | adding millions of numbers | not on standard Python |

For CPU-bound work, Python has the `multiprocessing` module, which uses several processes. There is also a separate **free-threaded** build without the GIL: experimental in Python 3.13, officially supported since 3.14. It is a separate program (such as `python3.14t`); the normal `python` command on Windows still has the GIL.

**Windows that freeze.** In Unit 5, a long handler froze the window. The cure is to start a thread in the handler and return at once. Let only the main thread touch the widgets. `root.after(100, check)` makes the event loop call `check` after 100 milliseconds; `check` can test whether the thread has finished and then update the label.

::: try
Four messages take 2 seconds each to send. (a) How long does sending take one by one, and with four threads? (b) Change the thread part of `notices.py` so that it sends four messages with `send(number)`. Step 1: make a list of four numbers and a list comprehension of threads.
:::

::: misconception
"More threads always make a program faster." Threads shorten *waiting*. On standard Python they do not shorten calculating.
:::

::: keyidea
Use threads when a program waits; because of the GIL they do not speed up calculations on standard Python.
:::

::: check
1. Would threads help to (a) send 200 emails, (b) find all prime numbers below ten million? Why?
2. Why are there two separate loops for `start()` and `join()`?
3. Is the example `notices.py` concurrent, parallel or both? Think of who does the waiting.
:::

## 8.9 Synchronization
The mess fund has Rs 1000. Two cashiers each pay Rs 300 at the same moment. Afterwards the program says Rs 700. Where did Rs 300 go?

::: definition
**Shared data** is data that more than one thread uses.

A **race condition** is a fault in which the result depends on the order in which threads happen to run.

A **critical section** is a part of the code that only one thread may run at a time.

**Synchronization** is making threads wait for each other at the right places, so that shared data stays correct.

A **lock** (`threading.Lock`) is an object that only one thread can hold at a time. Another thread that wants it waits.
:::

`balance = balance - 300` looks like one step, but it is three: **read**, **calculate**, **write**. If another thread runs between the read and the write, its change is lost.

```python
# fund_race.py - two threads change one balance (wrong)
import threading
import time

balance = 1000

def pay(amount):
    global balance
    old = balance                # read
    time.sleep(0.1)              # the other thread runs here
    balance = old - amount       # write

threads = [threading.Thread(target=pay, args=(300,)) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Balance: Rs", balance)
```

```text
Balance: Rs 700
```

```mermaid
%% caption: Figure 8.8 — How one payment is lost
sequenceDiagram
  participant A as Thread 1
  participant B as balance
  participant C as Thread 2
  A->>B: read 1000
  C->>B: read 1000
  A->>B: write 700
  C->>B: write 700
```

**Why the `sleep()`?** It makes the fault appear every time, so that we can study it. A plain `balance -= 300` has the same danger, but recent versions of Python change threads only at certain points, so the fault is seldom seen. That is worse, not better: the program passes your tests and fails one day with real money. Python does not promise that `-=` or `+=` is safe.

::: {.example title="The same fund with a lock"}
```python
# fund_lock.py - only one thread at a time may pay
import threading
import time

balance = 1000
lock = threading.Lock()

def pay(amount):
    global balance
    with lock:                       # wait until the lock is free
        old = balance
        time.sleep(0.1)
        balance = old - amount
                                     # the lock is free again here

threads = [threading.Thread(target=pay, args=(300,)) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Balance: Rs", balance)
```

```text
Balance: Rs 400
```

1. **One lock** is made once, outside the function, so both threads use the *same* lock.
2. **`with lock:`** takes the lock, runs the block and gives the lock back.
3. **The read and the write are both inside.** If only the write were locked, both threads could still read 1000.
4. **Check:** 1000 − 300 − 300 = 400.
:::

`with lock:` is the short form of `lock.acquire()` and `lock.release()`. It is safer, because it releases the lock even if an exception occurs in the block, as `with` does for files (Unit 3).

Keep the critical section short. Threads that wait for a lock run one after another, so a lock around everything removes the benefit of threads.

::: {.interactive file="race-condition.html"}
Suppose only the line `balance = old - amount` is inside `with lock:`. Can the program still print Rs 700? Write down an order of the steps that gives it. Choose "Only the write is locked" on the page and run the two threads in your order.
:::

::: try
A bus has one seat left, and two people book it at the same moment. Each thread runs: if `seats > 0`, sleep 0.1 s, then `seats -= 1` and print `Booked`; otherwise print `Full`. (a) What goes wrong? (b) Correct it with a lock. Step 1: decide which lines belong in the critical section: is the `if` one of them?
:::

::: misconception
"I have a lock, so my data is safe." A lock protects nothing by itself. It works only if **every** thread that uses the data takes the **same** lock. And if thread 1 holds lock A and waits for B, while thread 2 holds B and waits for A, both wait forever. This is called a **deadlock**. Use one lock where you can, or always take the locks in the same order.
:::

::: keyidea
Put the whole read-change-write of shared data inside `with lock:`, and use the same lock everywhere.
:::

::: check
1. Two threads run `pay(300)` in `fund_race.py`. List the steps that lead to 700.
2. What happens if `lock = threading.Lock()` is moved inside `pay()`?
3. Why is `with lock:` better than `acquire()` and `release()`?
:::

## 8.10 Thread life cycle
A student calls `t.start()` a second time to repeat a job and gets an error. Why?

::: definition
The **life cycle** of a thread is the set of states it passes through, from its creation to its end.
:::

| State | Meaning | How it gets there | `is_alive()` |
|---|---|---|---|
| **New** | object made, not started | `Thread(...)` | False |
| **Runnable** | ready, waiting for its turn | `start()` | True |
| **Running** | its code is being run | chosen by the system | True |
| **Blocked** (waiting) | waiting for something | `sleep()`, `join()`, a lock, I/O | True |
| **Terminated** | `run()` has ended | end of `run()`, or an exception | False |

```mermaid
%% caption: Figure 8.9 — Life cycle of a thread (a teaching model)
stateDiagram-v2
  [*] --> New: Thread()
  New --> Runnable: start()
  Runnable --> Running: gets its turn
  Running --> Runnable: turn is over
  Running --> Blocked: sleep, lock, join, I/O
  Blocked --> Runnable: wait is over
  Running --> Terminated: run() ends
  Terminated --> [*]
```

These five states are a **model**. The only question Python answers is `t.is_alive()`. It is True from the start of the thread until `run()` has ended.

::: {.example title="Watching a thread live and end"}
```python
# life_cycle.py - is_alive() before, during and after
import threading
import time

t = threading.Thread(target=time.sleep, args=(0.5,))
print("New:       ", t.is_alive())
t.start()
print("Started:   ", t.is_alive())
t.join()
print("Terminated:", t.is_alive())
try:
    t.start()
except RuntimeError as e:
    print("RuntimeError:", e)
```

```text
New:        False
Started:    True
Terminated: False
RuntimeError: threads can only be started once
```

1. **After `start()`** the thread sleeps for half a second: it is blocked, but alive.
2. **During `join()`** the *main* thread is blocked. When `join()` returns, `t` has terminated.
3. **A second `start()`** fails. To repeat the work, make a new `Thread` object.
:::

### How threads end
- **Normally**, when `run()` reaches its end. There is no method to stop a thread from outside.
- **By an exception.** Python prints the traceback, and only that thread ends. The others go on, and `join()` does not raise the error.
- **With the program**, for a **daemon thread**: one made with `daemon=True`. A program waits for its normal threads before it ends, but it does not wait for daemon threads. Use them only for background work that may be cut off.

`t.join(timeout=2)` waits at most two seconds. It returns `None` in every case, so call `t.is_alive()` to find out whether the thread has finished.

::: try
Add `t.join(timeout=0.1)` and a print of `t.is_alive()` to `life_cycle.py`, between "Started" and the existing `join()`. What is printed, and why? Step 1: compare 0.1 s with the length of the sleep.
:::

::: misconception
"`is_alive()` is False, so the thread has finished." It is also False for a thread that was never started. And a thread that sleeps is *not* dead: it is blocked, and `is_alive()` is True.
:::

::: keyidea
A thread goes from new, through runnable, running and blocked, to terminated; it can be started only once, and `is_alive()` is the only state Python shows.
:::

::: check
1. In which state is (a) a thread that waits for a lock, (b) a `Thread` object before `start()`?
2. Why does Figure 8.9 have no arrow from Blocked straight to Running?
3. One of three threads raises a ValueError that nobody catches. What happens to the other two?
:::

## 8.11 Django Overview
You can now write programs for your own computer. But the canteen wants its menu on every student's phone, with no installation. That means a website. Must you write the whole web server yourself?

::: definition
A **web server** is a program that waits for requests from browsers and sends back pages.

A **request** is the message a browser sends to ask for a page; a **response** is the message that comes back.

A **web framework** is a ready-made structure for building websites. It does the work that every site needs, and you write only what is special about yours.

**Django** is a free web framework for Python.
:::

### MVT: model, view, template
Django divides a site into three parts, the **MVT** pattern:

| Part | Job | Written in | Canteen example |
|---|---|---|---|
| **Model** | describes and stores the data | a Python class; Django makes the database table (compare Unit 6) | item name and price |
| **View** | takes a request, decides, returns a response | a Python function or class | "show today's menu" |
| **Template** | the look of the page | an HTML file with gaps for values (**HTML** is the language of web pages) | the menu as a table |

Django's own documentation writes **MTV**; it is the same three parts. Besides these there is the **URL configuration**, `urls.py`: a list that says which view answers which address (**URL**).

```mermaid
%% caption: Figure 8.10 — From request to response in Django
flowchart LR
  B[Browser] -->|1 request| U[urls.py]
  U -->|2 calls| V[View]
  V -.->|3 asks for data| M[Model]
  V -.->|4 fills| T[Template]
  V -->|5 response| B
```

1. The browser sends a request for a URL, such as `/menu/`.
2. Django looks in `urls.py` from top to bottom and calls the view of the first path that fits. If none fits, the answer is "404, page not found".
3. The view may ask a model for data, and
4. it may fill a template with that data. (Dotted arrows: not every view needs them.)
5. The view returns a response, and Django sends it to the browser.

### A first site, step by step
Use Command Prompt on Windows. A **virtual environment** is a folder with its own Python packages, so that this project does not disturb others. Django 6 needs Python 3.12 or newer; these steps were tested with Django 6.1.4 (December 2026).

**Step 1. Install and create.**

```bat
mkdir web
cd web
py -m venv .venv
.venv\Scripts\activate
python -m pip install django
django-admin startproject college
cd college
python manage.py startapp canteen
```

The prompt shows `(.venv)` while the environment is active. (On Linux, use `python3 -m venv .venv` and `source .venv/bin/activate`.) A **project** is the whole site with its settings. An **app** is one part of it with one job, such as the canteen. The files that matter now:

```text
college/              the project folder: run commands here
    manage.py         runs Django's commands
    college/
        settings.py   settings of the site
        urls.py       which URL goes to which view
    canteen/
        views.py      your views
        models.py     your models
```

**Step 2. Write a view.** Replace the contents of `canteen\views.py`:

```python
# canteen/views.py
from django.http import HttpResponse

def menu(request):
    return HttpResponse("<h1>Canteen</h1><p>Veg momo: Rs 150</p>")
```

A view receives the request object and must return a response. `<h1>` marks a large heading in HTML, and `<p>` a paragraph.

**Step 3. Give it a URL.** Change `college\urls.py` to:

```python
# college/urls.py
from django.contrib import admin
from django.urls import path
from canteen import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("menu/", views.menu),
]
```

`views.menu` has no brackets: Django calls it later, for each request.

**Step 4. Run it.**

```bat
python manage.py runserver
```

Leave this window open and visit `http://127.0.0.1:8000/menu/`. The address `127.0.0.1` is your own computer, and 8000 is the port. The browser shows:

```text
Canteen
Veg momo: Rs 150
```

Press Ctrl+C in the window to stop the server. A warning about "unapplied migrations" concerns database tables; this page does not use them. `http://127.0.0.1:8000/` gives a 404 page, because your list has no path for the empty address.

`runserver` is only for development, not for a public site. While it runs, it restarts when you save a Python file. It also answers each request in its own thread, so one slow page does not stop the others.

In a larger site, the view fills a template, and the data comes from models.

::: try
Add a page `/hours/` that shows `Open 7 am to 6 pm`. Step 1: write a view `hours(request)` in `canteen\views.py`. Step 2: add one line to `urlpatterns`.
:::

::: misconception
"The *view* is what the page looks like." In Django the view is the Python code that *decides* the response; the look is the **template**. Other books describe frameworks with MVC (model, view, controller). There, the controller does roughly the job of Django's view, and the view that of Django's template.
:::

::: keyidea
Django receives a request, `urls.py` chooses a view, and the view, with a model and a template if needed, returns the response.
:::

::: check
1. A page gives "404, page not found", but the view is written correctly. Which file do you check first?
2. Which part of MVT would you change to (a) make the menu text blue, (b) store a new field "spicy"?
3. What is the difference between a project and an app?
:::

## Connections
This unit uses the whole course. A thread class is inheritance from Unit 2, and `with lock:` is the `with` of Unit 3. The results of `findall()` go straight into the comprehensions and counters of Unit 4. Threads keep the windows of Unit 5 alive, and let a network server (Unit 7) talk to many clients. Django models are classes stored in a database (Unit 6).

You can now design classes, handle errors, store data, build windows, talk over a network and put a page in a browser.

Next, choose one real problem at your college, build the simplest version that works, and improve it.

## Summary
- A regex describes the shape of text; write it as a raw string. `re.split()` cuts text at a pattern.
- `\d`, `\w`, `\s` and `.` match one character each; a backslash before a special character makes it ordinary.
- A pattern checks shape only: check dates with `datetime` too, and treat an email pattern as a rough check.
- Quantifiers `?`, `*`, `+` and `{m,n}` repeat the part before them; they are greedy, and `?` after them makes them lazy.
- `match()` looks at the start, `fullmatch()` at the whole text, `search()` for the first place; test for `None`. `findall()` gives a list, shaped by the groups.
- `re.sub()` returns a new string; `\1` and `\2` put groups into it.
- Make a thread with `target=` or a subclass with `run()`; call `start()`, not `run()`, and wait with `join()`.
- Because of the GIL, threads help I/O-bound work, not CPU-bound work, on standard Python.
- A race condition loses changes to shared data; put the whole read-change-write inside `with lock:`.
- A thread is new, runnable, running, blocked or terminated, and starts only once. Django follows MVT: `urls.py` chooses a view, which returns the response.

## Key terms
| Term | Meaning |
|---|---|
| Regular expression (regex) | a pattern that describes the shape of text |
| Match / match object | text that fits a pattern / the object that describes it |
| Special character | a character with its own meaning in a pattern, such as `.` or `*` |
| Escape | put a backslash before a special character so that it means itself |
| Quantifier | says how many times the part before it may repeat |
| Greedy / lazy | takes as much / as little text as possible |
| Group | a part of a pattern in round brackets, readable separately |
| Character class | characters in square brackets; matches one of them |
| Character sequence | a row of parts that match text in the same order |
| Word boundary | the position `\b` between a word character and anything else |
| Process / thread | a running program / one line of execution inside it |
| Main thread | the thread every program starts with |
| Multi-threading | several threads in one process at the same time |
| Concurrency / parallelism | jobs in progress together / running at the same moment |
| I/O-bound / CPU-bound | mostly waiting / mostly calculating |
| GIL | the rule that only one thread runs Python code at a time |
| Race condition | a result that depends on the order in which threads run |
| Critical section | code that only one thread may run at a time |
| Synchronization | making threads wait so that shared data stays correct |
| Lock | an object that only one thread can hold at a time |
| Deadlock | threads wait for each other's locks forever |
| Thread life cycle | the states of a thread from creation to end |
| Web framework | a ready-made structure for building websites |
| Request / response | the browser's message / the answer to it |
| MVT | model, view, template: Django's three parts |

## Practice questions

### Short answer
**Q1.** What is a regular expression? Why are patterns written as raw strings? *[2 marks · Remember]*

**Q2.** Differentiate between `re.match()` and `re.search()` with an example. *[2 marks · Understand]*

**Q3.** Write the output of `re.findall(r"(\w+)=(\d+)", "a=5, b=12")` and of `re.split(r"[=,]\s*", "a=5, b=12")`. *[2 marks · Apply]*

**Q4.** Write a statement that replaces every whole number in `text` with `#`. *[2 marks · Apply]*

**Q5.** Differentiate between `start()` and `run()` of a thread. *[2 marks · Understand]*

**Q6.** A button handler downloads a file for 20 seconds and the window freezes. Why? How can a thread help? *[2 marks · Analyse]* *(links Unit 5)*

**Q7.** Define web framework. What does each letter of MVT stand for? *[2 marks · Remember]*

### Medium answer
**Q8.** Explain the quantifiers of regular expressions. Show the difference between greedy and lazy with an example. *[5 marks · Understand]*

**Q9.** Write a function `read_date(text)` that raises a ValueError with a clear message if the text does not have the shape YYYY-MM-DD or is not a real date, and otherwise returns `"DD/MM/YYYY"`. Test it with three inputs in `try`/`except`. *[5 marks · Apply]* *(links Unit 3)*

**Q10.** Draw and explain the life cycle of a thread. Which part of it can a Python program see? *[5 marks · Understand]*

**Q11.** Describe the path of a request through a Django site with a diagram. *[5 marks · Understand]*

### Long answer
**Q12.** Describe six functions of the `re` module. Write a program that finds the mobile numbers and the total of the amounts in a message, and prints the message with the numbers hidden. *[10 marks · Apply]*

**Q13.** What is multi-threading? When does it save time in Python? Explain a race condition with a program, and correct it with a lock. *[10 marks · Analyse]*

### Application
**Q14.** The exam office receives forms as lines such as `BT-07 sita@college.edu.np 2026-12-20`. Two threads give each valid form a number, but some forms get the same number. *[10 marks · Evaluate]* *(links Unit 2)*

```python
# forms_buggy.py - two forms get the same number
import threading
import time

last = 0

def register(form):
    global last
    number = last + 1
    time.sleep(0.1)              # write the form to the disk
    last = number
    print("Form", number)

for form in ["BT-07", "BT-08"]:
    threading.Thread(target=register, args=(form,)).start()
```

(a) Write a function `is_valid(line)` with a regex, and state two faults it cannot find. (b) Explain why both forms get number 1, and write a corrected program. (c) The office wants students to send forms from their phones. Judge whether Django is a better choice than the Tkinter window they use now, and name the parts of the Django site you would need.

## Answers

### Before you start
1. `['a', 'b;c']`. It cuts only at the exact text `", "`.
2. `"\n"` has one character, the newline. `r"\n"` has two: a backslash and an `n`.
3. It calls the `__init__` of the parent class, so that the parent's part of the object is prepared.

### 8.1 Split
1. When there is one fixed separator, as in clean comma-separated data. It is shorter and easier to read than a pattern.
2. `['a', 'b', 'c']`. `\s+` takes one or more spaces as a single separator.
3. The text starts with the separator, and the part before it is empty: `['', 'tea']`.

**Your turn:**

```python
>>> import re
>>> re.split(r"\s*-\s*", "9:00-11:30 - Lab 2")
['9:00', '11:30', 'Lab 2']
```

### 8.2 Working with special characters, dates, emails
1. `Rs. 50` and `Rsx 50`. The dot means any one character. `Rs 50` fails: after `Rs` the dot takes the space, and then the pattern still needs a space. Write `Rs\. 50` for a real dot.
2. `strptime()` raises a ValueError for an impossible date such as 2026-02-30. Without `except`, the program would stop instead of returning False.
3. `\d\d\.\d\d`

**Your turn:**

```python
>>> import re
>>> roll = r"[A-Z][A-Z]-\d\d\d-\d\d"
>>> bool(re.fullmatch(roll, "BT-101-07"))
True
>>> bool(re.fullmatch(roll, "bt-101-7"))
False
```

The second fails twice: small letters, and only one digit at the end.

### 8.3 Quantifiers
1. Only `haaa`. The `+` repeats the `a`, not `ha`. `(ha)+` would fit `haha`.
2. `77` and `777`.
3. `<b>hi</b>`, the whole text, because `.+` is greedy and runs to the last `>`. Use `<.+?>` or `<[^>]+>`.

**Your turn:**

```python
>>> import re
>>> price = r"Rs\.? ?\d+"
>>> [bool(re.fullmatch(price, p)) for p in ["Rs 450", "Rs.450", "Rs450", "Rs"]]
[True, True, True, False]
```

### 8.4 Match and findall
1. `['1', '2']`: one digit for each match. With `\d+` it returns `['12']`.
2. The first returns a match object, because the text starts with `tea`. The second returns `None`, because `momo` is not at the start.
3. Three, one for each group.

**Your turn:**

```python
>>> import re
>>> order = "momo x2, tea x3, lassi x1"
>>> {item: int(n) for item, n in re.findall(r"(\w+) x(\d+)", order)}
{'momo': 2, 'tea': 3, 'lassi': 1}
```

### 8.5 Character sequences and substitute
1. In `^[0-9]` it is outside the brackets and means the start of the text: a digit at the start. In `[^0-9]` it is first inside the brackets and means "not": any character except a digit.
2. `re.sub(r"[^0-9]", "", "984-100 0002")` gives `'9841000002'`. (`\D` also works.)
3. It gives `'coffeecher'`, because `tea` is part of `teacher`. Use `r"\btea\b"`.

**Your turn:**

```python
>>> import re
>>> re.sub(r"(\w+), (\w+)", r"\2 \1", "Rai, Sita")
'Sita Rai'
```

### 8.6 Search method
1. `re.fullmatch(r"[A-Za-z0-9]+", password)`. Every character must obey the rule. `search()` would accept a password with one good character anywhere.
2. `'12'`. `search()` returns only the first match from the left. `findall()` would give both.
3. `amount` and `date` would be `None`, so `amount.group(1)` would raise an AttributeError and the program would stop.

**Your turn:**

```python
# room.py - find the room number
import re

text = "Lab moved to Room 204 today"
m = re.search(r"Room (\d+)", text)
if m:
    print(m.group(1))
else:
    print("No room")
```

```text
204
```

### 8.7 Class and threads
1. The same three texts, but in another order: `Main: taking the next order`, `Main: serving`, and after one second `Ready: momo`. The food is "served" before it is ready.
2. `start()` returns at once. Until the thread has finished, `t.total` may still be 0. `join()` guarantees that `run()` has ended.
3. `run()` is an ordinary method call in the main thread. No new thread was made, so nothing could overlap. He must call `start()`.

**Your turn:**

```python
# sms_thread.py - send one message in a thread
import threading
import time

class SmsThread(threading.Thread):
    def __init__(self, number):
        super().__init__()
        self.number = number

    def run(self):
        time.sleep(0.5)
        print("Sent to", self.number)

t = SmsThread("9800000001")
t.start()
t.join()
```

```text
Sent to 9800000001
```

### 8.8 Multi-threading
1. (a) Yes: sending an email is mostly waiting for the network, so the waits overlap. (b) No: it is calculation, and on standard Python the GIL lets only one thread calculate at a time.
2. The first loop starts all threads, so that they wait together. The second waits for all of them. With both calls in one loop, each thread would finish before the next started.
3. Concurrent: the three jobs are in progress together. It is not parallel calculation, because during `sleep()` no thread runs any Python code. They only wait at the same time.

**Your turn:** (a) One by one: 4 × 2 = 8 seconds. With four threads: about 2 seconds.

(b)

```python
# send_four.py - four messages at the same time
import threading
import time

def send(number):
    time.sleep(2)

numbers = ["9800000001", "9800000002", "9800000003", "9800000004"]
begin = time.perf_counter()
threads = [threading.Thread(target=send, args=(n,)) for n in numbers]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"{len(numbers)} sent in {time.perf_counter() - begin:.0f} seconds")
```

```text
4 sent in 2 seconds
```

### 8.9 Synchronization
1. Thread 1 reads 1000 and sleeps. Thread 2 also reads 1000 and sleeps. Thread 1 writes 1000 − 300 = 700. Thread 2 writes 1000 − 300 = 700 over it. The first payment is lost.
2. Every call makes its own new lock, which nobody else holds. No thread ever waits, and the race is back: Rs 700.
3. It always releases the lock, even when an exception occurs, and you cannot forget it. A lock that is never released makes the other threads wait forever.

**Your turn:** (a) Both threads see `seats > 0` before either subtracts. Both print `Booked`, and `seats` becomes −1.

(b) The `if` belongs in the critical section, because the decision depends on the shared value:

```python
# last_seat.py - check and change inside one lock
import threading
import time

seats = 1
lock = threading.Lock()

def book():
    global seats
    with lock:
        if seats > 0:
            time.sleep(0.1)
            seats -= 1
            print("Booked")
        else:
            print("Full")

threads = [threading.Thread(target=book) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Seats left:", seats)
```

```text
Booked
Full
Seats left: 0
```

### 8.10 Thread life cycle
1. (a) Blocked (waiting). (b) New.
2. When the wait is over, the thread is only *ready*. Another thread may be running, so it must first get its turn: Blocked → Runnable → Running.
3. They go on normally. Python prints the traceback, and only the thread with the error ends.

**Your turn:** It prints True. `join(timeout=0.1)` gives up after 0.1 s, but the thread sleeps for 0.5 s, so it is still alive. The next `join()`, without a timeout, waits until it ends.

### 8.11 Django Overview
1. `urls.py`. A 404 means that no path in the list fits the address: perhaps the line is missing or misspelled.
2. (a) The template, which holds the look. (b) The model, which describes the data.
3. A project is the whole site with its settings and main `urls.py`. An app is one part of the site with one job. A project can contain several apps.

**Your turn:** Add to `canteen\views.py`:

```python
def hours(request):
    return HttpResponse("Open 7 am to 6 pm")
```

and to the list in `college\urls.py`:

```python
    path("hours/", views.hours),
```

Then open `http://127.0.0.1:8000/hours/`.

### Practice questions
**Q1.** A regular expression is a pattern that describes the shape of text, used to find, check, cut or replace text. Patterns contain many backslashes, such as `\d` and `\b`. In a normal string Python may change them first (`"\b"` becomes a backspace); a raw string `r"..."` keeps them for the `re` module.

**Q2.** `re.match()` looks only at the start of the text; `re.search()` finds the first match anywhere. For the text `"Room 12"`, `re.match(r"\d+", text)` returns `None`, but `re.search(r"\d+", text).group()` returns `'12'`.

**Q3.** `[('a', '5'), ('b', '12')]`: two groups give tuples. The split gives `['a', '5', 'b', '12']`.

**Q4.** `text = re.sub(r"\d+", "#", text)`. The `+` makes a whole number one match, and the result is stored because `sub()` returns a new string.

**Q5.** `run()` contains the work of the thread. Calling `run()` directly is an ordinary call in the current thread. `start()` makes a new thread, which then calls `run()`, and returns at once. `start()` can be called only once for each thread.

**Q6.** The event loop waits until the handler returns, so for 20 seconds it cannot redraw the window or answer clicks. If the handler starts a thread for the download and returns at once, the loop continues. The main thread then updates the widgets when the thread has finished.

**Q7.** A web framework is a ready-made structure for building websites; it does the common work, and the programmer writes the special parts. M is the model (the data), V the view (takes a request and returns a response), and T the template (the look of the page).

**Q8.** Marking points: definition (½ mark); `?`, `*`, `+` (1½ marks); `{n}`, `{m,n}`, `{m,}` (1 mark); greedy and lazy explained (1 mark); example with output (1 mark).

Model answer: A quantifier says how many times the part just before it may repeat. `?` means zero or one time, so `plates?` fits `plate` and `plates`. `*` means zero or more times, so `\d*` fits even an empty text. `+` means one or more times, so `\d+` needs at least one digit.

Braces give exact numbers. `\d{4}` is exactly four digits, as in a year. `\d{1,2}` is one or two digits, as in a day. `\d{3,}` is three or more. With these, a date is written `\d{4}-\d{2}-\d{2}`. A quantifier works on one character or class, or on a whole group: in `(ha)+` the group `ha` is repeated.

Quantifiers are greedy: they take as much text as they can while the pattern still fits. With an extra `?` they become lazy and take as little as they can.

```python
>>> import re
>>> re.findall(r"<.+>", "<b>momo</b>")
['<b>momo</b>']
>>> re.findall(r"<.+?>", "<b>momo</b>")
['<b>', '</b>']
```

In the first call, `.+` runs on to the last `>`, so there is one long match. In the second, `.+?` stops at the first `>`, so each tag is found separately. The same result comes from `<[^>]+>`, which says "any characters except `>`" and is often clearer.

**Q9.** Marking points: `fullmatch()` with a correct pattern (1 mark); `raise ValueError` with a message for the wrong shape (1 mark); `strptime()` for the real date (1 mark); groups used to build the result (1 mark); tests in `try`/`except` with output (1 mark).

```python
# read_date.py - check a date and turn it around
import re
from datetime import datetime

def read_date(text):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m is None:
        raise ValueError(f"{text}: write it as YYYY-MM-DD")
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError(f"{text}: there is no such day")
    year, month, day = m.groups()
    return f"{day}/{month}/{year}"

for text in ["2026-12-15", "15 Dec", "2026-02-30"]:
    try:
        print(read_date(text))
    except ValueError as e:
        print("Error:", e)
```

```text
15/12/2026
Error: 15 Dec: write it as YYYY-MM-DD
Error: 2026-02-30: there is no such day
```

The pattern checks the shape of the whole text, and its three groups give the year, month and day. A wrong shape gives `None`, so the function raises a ValueError with its own message. The pattern cannot know that February has no 30th day, so `strptime()` checks the calendar. Its error is caught, and a clearer one is raised. The calling code catches the exception, prints the message and goes on with the next text, so one bad date does not stop the program.

**Q10.** Marking points: diagram with five states and correct arrows (2 marks); explanation of the states (2 marks); `is_alive()` and its values (1 mark).

Model answer: The life cycle is the set of states that a thread passes through from its creation to its end.

Diagram (as in Figure 8.9): New → (`start()`) → Runnable ⇄ Running → (`run()` ends) → Terminated; Running → (`sleep()`, lock, `join()`, I/O) → Blocked → (wait is over) → Runnable.

*New:* the `Thread` object has been made, but `start()` has not been called. *Runnable:* after `start()`, the thread is ready and waits for its turn. *Running:* its statements are being run. When its turn is over it becomes runnable again. *Blocked:* it waits for something, for example the end of `sleep()`, a lock held by another thread, another thread in `join()`, or data from a file or network. When the wait is over it becomes runnable, not running, because another thread may have the turn. *Terminated:* `run()` has ended, normally or by an exception. A terminated thread cannot be started again; `start()` then raises a RuntimeError, so a new object is needed.

These states are a model. A Python program cannot ask for the exact state. It can only call `is_alive()`, which returns False for a new thread, True from its start until its end, including while it is blocked, and False after it has terminated. To wait for the end of a thread, the program calls `join()`.

**Q11.** Marking points: request and response (1 mark); `urls.py` (1 mark); view (1 mark); model and template (1 mark); diagram (1 mark).

Model answer: A request is the message that a browser sends to ask for a page, and the response is the message that comes back. Django divides the work between a URL list, views, models and templates.

Diagram (as in Figure 8.10): Browser → request → `urls.py` → View → response → Browser, with View → Model (data) and View → Template (look) when needed.

First, the browser sends a request for an address such as `/menu/`. Django compares the address with the paths in `urls.py`, from top to bottom. The line `path("menu/", views.menu)` fits, so Django calls the view `menu` and passes it the request object. If no path fits, Django answers with "404, page not found".

The view is a Python function that decides what to answer. If it needs stored data, it asks a model, a class that describes a database table. If the page is larger, the view fills a template, an HTML file with gaps for the values. A very simple view needs neither: it returns `HttpResponse("...")` directly.

Finally the view returns the response. Django sends it to the browser, and the browser draws the page.

The division has a clear benefit. The look can be changed in the template without touching the Python code, and a new page needs only a new view and one new line in `urls.py`.

**Q12.** Marking points:

- Six functions, each with its purpose and result (6 marks).
- Program: pattern for mobile numbers (1 mark), amounts and total with `int()` (1 mark), hiding with groups (1 mark), correct output (1 mark).

Model answer: The `re` module works with regular expressions, patterns that describe the shape of text. In every function the pattern comes first and is written as a raw string.

1. **`re.match(pattern, text)`** looks only at the start of the text. It returns a match object, or `None`. Example: `re.match(r"\d+", "12 plates").group()` is `'12'`.
2. **`re.fullmatch(pattern, text)`** succeeds only if the whole text fits. It is the right choice for checking input, for example `re.fullmatch(r"\d{4}", year)`.
3. **`re.search(pattern, text)`** finds the first match anywhere in the text. It also returns a match object or `None`, so the result must be tested before `.group()` is called.
4. **`re.findall(pattern, text)`** returns a list of all matches. Without groups the items are whole matches; with one group they are the texts of that group; with more groups they are tuples.
5. **`re.split(pattern, text)`** cuts the text at every match and returns a list. `re.split(r"\s*[,;]\s*", "momo, tea;lassi")` gives three items, although the separators differ.
6. **`re.sub(pattern, replacement, text)`** returns a new string with every match replaced. In the replacement, `\1` and `\2` stand for the groups. The original string does not change.

```python
# message_report.py - numbers, total and a safe copy of a message
import re

message = ("Ram 9841000002 paid Rs 4,500. "
           "Sita 9800000001 paid Rs 3000.")

numbers = re.findall(r"\b9[78]\d{8}\b", message)
amounts = re.findall(r"Rs (\d[\d,]*)", message)
total = sum(int(a.replace(",", "")) for a in amounts)
safe = re.sub(r"\b(9[78])\d{6}(\d{2})\b", r"\1******\2", message)

print("Numbers:", numbers)
print("Total: Rs", total)
print(safe)
```

```text
Numbers: ['9841000002', '9800000001']
Total: Rs 7500
Ram 98******02 paid Rs 4,500. Sita 98******01 paid Rs 3000.
```

The first pattern means: 9, then 7 or 8, then eight digits. The word boundaries `\b` stop it from fitting inside a longer number. It has no group, so `findall()` returns whole numbers. The second pattern has one group, so only the amount is returned, without `Rs`. The class `[\d,]` allows commas; with `\d+`, `Rs 4,500` would be read as 4. The amounts are strings, so `replace()` removes the commas and `int()` converts them before the sum: 4500 + 3000 = 7500.

For hiding, the first two and last two digits are groups and the six digits between them are not. The replacement puts the groups back with stars between them. `findall()` is used because there are several numbers; `search()` would give only the first. The patterns check only the shape: they cannot tell whether a number is really in use.

**Q13.** Marking points:

- Thread and multi-threading (1 mark).
- I/O-bound and CPU-bound work, and the GIL (2 marks).
- Race condition defined, with the steps read, calculate, write (2 marks).
- Program that shows the race, with output (2 marks).
- Lock, critical section and corrected program with output (3 marks).

Model answer: A thread is one line of execution inside a process. Multi-threading is running several threads in one process at the same time. The threads share the memory of the process, so they can work on the same data.

In Python, threads save time when the work is I/O-bound, that is, when it mostly waits for a network, a file or a user. While one thread waits, another can run. Three replies that take 3, 2 and 1 seconds need 6 seconds one by one, but about 3 seconds with three threads. Threads do not save time for CPU-bound work on standard Python. The GIL, the global interpreter lock, lets only one thread run Python code at a time, so calculating threads only take turns. Free-threaded builds without the GIL exist, but they are separate builds.

Sharing data brings a danger. A race condition is a fault in which the result depends on the order in which threads run. Adding to a shared number has three steps: read, calculate, write. If two threads both read the old value before either writes, one change is lost.

```python
# votes_race.py - two votes, one is lost
import threading
import time

votes = 0

def vote():
    global votes
    old = votes
    time.sleep(0.1)
    votes = old + 1

threads = [threading.Thread(target=vote) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Votes:", votes)
```

```text
Votes: 1
```

Both threads read 0, and both write 1. The `sleep()` makes the fault appear every time. Without it, the fault would be rare, but still possible.

The three steps are a critical section: only one thread at a time may run them. A lock makes sure of this. Only one thread can hold it; the others wait.

```python
# votes_lock.py - every vote is counted
import threading
import time

votes = 0
lock = threading.Lock()

def vote():
    global votes
    with lock:
        old = votes
        time.sleep(0.1)
        votes = old + 1

threads = [threading.Thread(target=vote) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Votes:", votes)
```

```text
Votes: 2
```

Now the second thread waits at `with lock:` until the first has written 1. It then reads 1 and writes 2. The lock must be one shared object, made outside the function, and every thread that changes `votes` must use it. The read must be inside the block too. `with` releases the lock even after an exception. The critical section should be short, because threads wait for each other there. With two or more locks there is also the danger of a deadlock, in which threads wait for each other forever.

**Q14.** Marking points:

- (a) `fullmatch()` with a suitable pattern (2 marks); two faults it cannot find (1 mark).
- (b) The race explained (2 marks); corrected program with one shared lock and output (3 marks).
- (c) A judgement with reasons (1 mark); the parts of the Django site (1 mark).

Model answer: (a)

```python
# form_check.py - check the shape of one form
import re

FORM = r"[A-Z]{2}-\d{2} [\w.+-]+@[\w.-]+\.\w+ \d{4}-\d{2}-\d{2}"

def is_valid(line):
    return re.fullmatch(FORM, line) is not None

print(is_valid("BT-07 sita@college.edu.np 2026-12-20"))
print(is_valid("BT-7 sita@college 2026-12-20"))
print(is_valid("BT-07 sita@college.edu.np 2026-99-99"))
```

```text
True
False
True
```

`fullmatch()` is used because the whole line must fit. The third line shows a fault that the pattern cannot find: an impossible date. `datetime.strptime()` would find it. The pattern also cannot tell whether the email address exists; only a confirmation message can. Nor does it know whether roll number 07 belongs to a student.

(b) The variable `last` is shared. The first thread reads 0, calculates 1 and waits for the disk. During this wait the second thread also reads 0 and calculates 1. Both write 1 and print `Form 1`. This is a race condition: the read and the write are separated, and another thread runs between them. The correction puts all the steps into one critical section, protected by one lock:

```python
# forms_fixed.py - every form gets its own number
import threading
import time

last = 0
lock = threading.Lock()

def register(form):
    global last
    with lock:
        number = last + 1
        last = number
    time.sleep(0.1)              # slow work, outside the lock
    with lock:
        print("Form", number)

threads = [threading.Thread(target=register, args=(form,))
           for form in ["BT-07", "BT-08"]]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Last number:", last)
```

```text
Form 1
Form 2
Last number: 2
```

The order of the first two lines may differ. The number is taken and stored in one step, so no two forms can share it. The slow disk work is outside the lock, so the forms still overlap. The second `with lock:` keeps the printed lines apart.

(c) Django is the better choice here. A Tkinter window works only on the computer where the program is installed, so students would have to come to the office. A Django site is reached from any phone with a browser, and needs no installation by the students. It is more work: the site needs a server that is always on, and `runserver` is not suitable for that. If only two clerks in one office used the program, the window would be enough.

The site needs a **model** for a form (roll number, email, date), a **view** that checks the data and stores it, a **template** with the boxes to fill in, and a line in **`urls.py`** that connects an address to the view. The checks of part (a) belong in the view.

## Further reading
- Al Sweigart, *Automate the Boring Stuff with Python* (2nd Edition, No Starch Press): finding text with regular expressions, with many small programs.
- Eric Matthes, *Python Crash Course* (2nd Edition, No Starch Press): its project section builds a Django site step by step.
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a short reference to the `re` and `threading` modules.
- The official documentation at docs.python.org: "Regular Expression HOWTO", and the Library Reference pages "re" and "threading". For Django, the tutorial "Writing your first Django app" at docs.djangoproject.com.
