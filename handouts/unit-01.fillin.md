# Unit 1: Python Fundamentals Review

## Session 1: How Python runs; data structures (1.1, 1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The {{compiler}} checks the grammar of the whole file and turns it into {{bytecode}}. The {{Python Virtual Machine (PVM)}} runs the bytecode.

**2.** A grammar mistake anywhere gives a {{SyntaxError}}, and {{no}} line runs. A runtime error, such as a TypeError, stops the program at {{the line where it happens}}. In a traceback, read the {{last}} line first.

**3.** Never save your own file as `email.py` or `random.py`: it {{hides a standard module}} from other programs in the same folder.

**4.** Complete the table from memory.

| Criterion | list | tuple | set | dict |
|-------------|------------|------------|------------|----------------|
| Literal | `[78, 65, 90]` | `(27.7, 85.3)` | `{5, 7, 12}` | `{"momo": 180}` |
| Keeps order | yes | {{yes}} | {{no}} | {{yes}} |
| Access by | index | {{index}} | {{`in` only}} | {{key}} |
| Mutable | yes | {{no}} | {{yes}} | {{yes}} |
| Duplicates | allowed | {{allowed}} | {{removed}} | {{keys unique}} |

**5.** `type({})` is {{dict}}; an empty set is {{set()}}. A one-item tuple needs a comma: {{(5,)}}.

**6.** In `order.py`, the menu prices are a {{dict}} and one order is a {{list}}. Why would a set give a wrong bill for the order `["chicken momo", "milk tea", "milk tea"]`?

::: answer 3
A set removes duplicates, so the two cups of milk tea would become one. The bill would be wrong, and the order of the items would be lost.
:::

## Session 2: Slicing and string methods (1.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A slice `s[start:stop:step]` goes from `start` up to, but {{not including}}, `stop`. Negative indexes count from the right, starting at {{-1}}.

**2.** Complete with `city = "Pokhara"`.

| Expression | Result |
|------------------|--------------|
| `city[0], city[-1]` | `('P', 'a')` |
| `city[0:4]` | `'Pokh'` |
| `city[4:]` | {{'ara'}} |
| `city[::2]` | {{'Pkaa'}} |
| `city[::-1]` | {{'arahkoP'}} |
| `city[2:100]` | {{'khara'}} |
| `city[7]` | {{IndexError}} |

**3.** `city[0] = "P"` gives a {{TypeError}}, because strings are {{immutable}}. Repair: `city =` {{"P" + city[1:]}}.

**4.** Every string method {{returns a new string}}. To keep the result of `upper()`, write {{name = name.upper()}}.

**5.** If the substring is missing, `find()` gives {{-1}} but `index()` raises a {{ValueError}}. `"20.5".isdigit()` is {{False}}, because the dot is not a digit.

**6.** Mask `phone = "9841234567"` as `98******67` in one expression:

```python
masked = {{phone[:2] + "*" * 6 + phone[-2:]}}
```

**7.** Explain why `name.strip().upper()` on a line of its own leaves `name` unchanged.

::: answer 3
Strings are immutable, so the methods return a new string. Here the new string is not assigned to any name, so Python throws it away and `name` still holds the old text.
:::

## Session 3: split and join; input and output (1.3, 1.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `split()` {{gives}} a list; `join()` {{takes}} a list. `join()` is called on the {{separator}}, and every item must be a {{string}}.

**2.** `"ram  hari".split()` gives {{['ram', 'hari']}}, but `"ram  hari".split(" ")` gives {{['ram', '', 'hari']}}.

**3.** Complete `make_email.py`:

```python
raw = "  sita KUMARI   sharma "
parts = {{raw.split()}}
full_name = {{" ".join(parts)}}.title()
user = (parts[0] + "." + {{parts[-1]}}).lower()
```

Output: `Sita Kumari Sharma` and {{sita.sharma@college.edu.np}}.

**4.** `input()` always returns a {{str}}, so convert first with `int()` or {{float()}}.

**5.** In `print()`, {{sep}} goes between values and {{end}} goes after the last one. Complete what the screen shows.

| Code | Screen |
|--------------------------------|------------------|
| `print(2026, 12, 15, sep="-")` | `2026-12-15` |
| `print("A", "B", "C", sep="")` | {{ABC}} |
| `print("Loading", end="")` then two `print(".", end="")` then `print(" done")` | {{Loading.. done}} |
| `print(1, 2, sep="/", end="!")` | {{1/2!}} |

**6.** A user types `4 5 6` at `a, b = input().split()`. What happens, and why?

::: answer 3
A ValueError: too many values to unpack. `split()` gives three strings, but there are only two names on the left to receive them.
:::

## Session 4: Output formatting (1.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The parts of a format specification, in order: {{fill}}, {{align}}, {{width}}, comma, {{precision}}, {{type}}. Width is the {{minimum}} number of characters.

**2.** With only a width, strings go {{left}} and numbers go {{right}}. `<` is left, `>` is right and {{^}} is centre.

**3.** Complete the five steps with `total = 3520`.

| Step | Code | Result |
|-----|------------------------|---------------------|
| 1 | `"Rs {total}"` | `'Rs {total}'` |
| 2 | `f"Rs {total}"` | {{'Rs 3520'}} |
| 3 | `f"Rs {total:.2f}"` | {{'Rs 3520.00'}} |
| 4 | `f"Rs {total:,.2f}"` | {{'Rs 3,520.00'}} |
| 5 | `f"Rs {total:>12,.2f}"` | {{'Rs     3,520.00'}} |

**4.** `f"{42:05d}"` gives {{00042}}; `f"{0.4567:.1%}"` gives {{45.7%}}; `f"[{'Kathmandu':5}]"` gives {{[Kathmandu]}}. `.2f` {{rounds}}; it does not just cut.

**5.** The canteen bill columns are 18 + 4 + 8 + 10 = {{40}} characters. The name column uses the spec `<18`; the amount column, right-aligned in 10 with commas and 2 decimals, uses {{>10,.2f}}. The totals label is {{30}} characters wide.

**6.** `"{1} before {0}".format("A", "B")` gives {{'B before A'}}.

**7.** In the "messy to neat" activity, why is `strip()` alone not enough to clean `"RAM  thapa"`?

::: answer 3
`strip()` removes spaces only from the two ends, so the double space inside the name stays. `" ".join(name.split())` splits at any run of spaces and rejoins the words with single spaces.
:::

## Session 5: Operators, flow, indentation, if (1.6–1.9)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `-7 // 2` is {{-4}}, because `//` rounds {{down}}. `2 ** 3 ** 2` is {{512}}. `"" or "Guest"` gives {{'Guest'}}.

**2.** Precedence: arithmetic, then comparisons, then `not`, then {{and}}, then {{or}}. Use `is` only with {{None}}.

**3.** `if choice == 1 or 2:` is always true. Write it correctly: {{if choice in (1, 2):}}

**4.** The three basic control structures: sequence, {{selection}} and {{repetition}}. Complete the trace of `halving.py` (`count = 0`, `x = 10`, `while x >= 1: x = x / 2; count += 1`).

| Pass | `x` before | `x >= 1` | `x` after | `count` |
|-----|-----------|----------|----------|---------|
| 1 | 10 | True | 5.0 | 1 |
| 2 | {{5.0}} | {{True}} | {{2.5}} | {{2}} |
| 3 | {{2.5}} | {{True}} | {{1.25}} | {{3}} |
| 4 | {{1.25}} | {{True}} | {{0.625}} | {{4}} |
| – | {{0.625}} | {{False}} | – | – |

**5.** A block starts after a line ending in a {{colon}}; PEP 8 says {{4}} spaces per level. In `indent_b.py`, `print("done")` is at level 0, so it runs {{once}}.

**6.** `bool("0")` is {{True}}; `bool([])` is {{False}}. In an `if`/`elif`/`else` chain only the {{first}} true block runs.

**7.** Why must `if marks >= 80:` come before `elif marks >= 40:` when grading?

::: answer 3
Only the first true test runs. If `marks >= 40` came first, a student with 95 would match it and get only "Pass"; the stricter test must come first.
:::

## Session 6: Loops, range, break and continue (1.10–1.13)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A `while` loop tests its condition {{before}} each pass. Use it when the number of passes is {{unknown}}. If the variable never changes, the loop is {{infinite}}.

**2.** In `fee_growth.py` the fee starts at Rs 80,000 and rises 8% a year. After year 3 it is Rs {{100,776.96}}, so it passes Rs 100,000 after {{3}} years.

**3.** A `for` loop visits every item of an {{iterable}}. For a dictionary, `.items()` gives {{(key, value)}} pairs; `enumerate()` gives (position, item) pairs.

**4.** Complete the table.

| Call | Numbers |
|------------------|-------------|
| `range(5)` | `0 1 2 3 4` |
| `range(1, 6)` | {{1 2 3 4 5}} |
| `range(2, 11, 3)` | {{2 5 8}} |
| `range(10, 0, -3)` | {{10 7 4 1}} |
| `range(10, 1)` | {{none (empty)}} |

**5.** `break` ends the {{innermost}} loop at once; `continue` skips the rest of the {{current pass}}. A loop's `else` runs only if the loop was not ended by {{break}}.

**6.** In `class_average.py`, `marks = [72, -1, 85, 64, -1, 90]` and `-1` means absent. It prints: Present: {{4}}, average: {{77.75}}.

**7.** In `atm_pin.py`, the correct PIN is typed on the third try. Is the card blocked? Explain.

::: answer 3
No. Two "Wrong PIN." lines print, then "PIN correct. Welcome!". The `break` ends the loop, so the loop's `else`, which blocks the card, does not run.
:::
