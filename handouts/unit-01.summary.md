# Unit 1: Python Fundamentals Review — Summary

## Big ideas

- Python **compiles the whole script** to bytecode, then the PVM runs it: a SyntaxError stops everything before line 1; a runtime error stops the program at its line.
- Choose a structure by the question you ask: which position? (**list**, or **tuple** if it must not change), is it there? (**set**), what value goes with this key? (**dict**).
- Strings are **immutable**: slicing reads parts, and every string method **returns a new string**. `split()` gives a list; `sep.join(list)` rebuilds one.
- `input()` always returns a **str**; `print()` puts `sep` between values and `end` after them. A format specification `[fill][align][width][,][.precision][type]` controls how a value looks.
- Programs are built from sequence, selection and repetition; **indentation is grammar**. Only the first true block of an `if` chain runs; `break` leaves the innermost loop, `continue` skips one pass.

## Key terms

| Term | Meaning |
|----------------------|------------------------------------------------------------|
| PVM | the part of Python that runs bytecode |
| Mutable / immutable | can / cannot be changed after it is created |
| Index / slice | position from 0 (or -1 at the right) / `s[start:stop:step]`, stop not included |
| Method | a function that belongs to a value, called with a dot |
| f-string | a string starting with `f`; each `{expression}` is replaced by its value |
| Format specification | the part after a colon in `{}`, e.g. `:>10,.2f` |
| Width | the *minimum* number of characters a value takes |
| Precedence | which operator is applied first (`and` before `or`) |
| Block (suite) | statements indented under a line ending in `:` |
| Iterable | an object that gives its items one at a time |
| `break` / `continue` | end the innermost loop / skip to its next pass |

## Algorithms and code at a glance

- **Slicing** (`city = "Pokhara"`): `city[:4]` → `'Pokh'`, `city[-3:]` → `'ara'`, `city[::-1]` → `'arahkoP'`; `city[7]` → IndexError, `city[2:100]` → `'khara'`.
- **Clean a name:** `" ".join(raw.split()).title()` turns `"  sita KUMARI   sharma "` into `Sita Kumari Sharma`. Mask: `phone[:2] + "*" * 6 + phone[-2:]` → `98******67`.
- **Searching:** `find()` gives -1 when missing, `index()` raises ValueError. `"a,b,,c".split(",")` gives 4 items.
- **Input:** `length, width = input().split()`, then `float()` each piece. `print(1, 2, sep="/", end="!")` shows `1/2!`.
- **Formatting:** `f"Rs {total:,.2f}"` → `Rs 3,520.00`; `f"[{'momo':*^10}]"` → `[***momo***]`; `f"{42:05d}"` → `00042`; `f"{0.4567:.1%}"` → `45.7%`; `"{} plates of {}".format(3, "momo")`. Plan columns: 18 + 4 + 8 + 10 = 40.
- **Operators:** `-7 // 2` → `-4`, `2 ** 3 ** 2` → 512, `"" or "Guest"` → `'Guest'`; write `choice in (1, 2)`.
- **Loops:** `range(10, 0, -3)` → 10 7 4 1; `range(10, 1)` is empty. A loop's `else` runs only if no `break` happened (`atm_pin.py`).

## Mistakes to avoid

- "A typo on line 50 lets lines 1 to 49 run." Only for runtime errors; a SyntaxError stops everything.
- "`{}` is an empty set." It is a dict; use `set()`. A one-item tuple is `(5,)`.
- "`name.upper()` changes `name`." It returns a new string: `name = name.upper()`.
- "`input()` gives a number." It gives a str: `int(input("Age: ")) + 1`.
- "Width cuts long text" and "`.2f` just cuts digits." Width is a minimum; `.2f` rounds.
- "`if day == "Sat" or "Sun":` tests both days." It is always true; use `day in ("Sat", "Sun")`. Put the strictest `elif` test first.

## Exam checklist

- I can explain why a SyntaxError stops a whole script, and why strings are immutable, with an example. *(2 marks)*
- I can write slices and f-strings for given output, e.g. `amount` right-aligned in 15 with commas and 2 decimals. *(2 marks)*
- I can list the values of a `range()` call and tell `break` from `continue`. *(2 marks)*
- I can compare list, tuple, set and dict under four criteria, and explain five string methods with outputs. *(5 marks)*
- I can write a program that cleans a messy name and masks a number, and explain indentation with two programs. *(5 marks)*
- I can explain output formatting with an aligned mark sheet, and `while`, `for`, `range()`, `break`, `continue` and loop `else` with one program. *(10 marks)*
- I can find and classify every error in a buggy program (before or while running) and correct it. *(10 marks)*
