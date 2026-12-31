# Unit 3: Exception Handling and File Handling — Summary

## Big ideas

- Errors come in three kinds: a **syntax error** stops the program before it starts, an **exception** stops it while it runs, and a **logic error** never stops it, so it gives a wrong answer with no message.
- `try` holds the risky code, `except` handles a matching exception, `else` runs only on success, `finally` runs always. After an exception Python **never goes back** to the failed line.
- Only the **first matching** `except` runs, and a parent class catches its children: write the child before the parent. `raise` reports a broken rule; a **custom exception** inherits from `Exception` and can carry data for the handler.
- The **mode** decides what happens to old contents: `r` reads, `a` keeps, `w` destroys, `x` refuses. Always give `encoding="utf-8"`. To update a text file, read all, change in memory, write all back.
- Most file problems are **OSErrors**, but UnicodeDecodeError is a ValueError. `with` always closes the file but does **not** handle the exception.

## Key terms

| Term | Meaning |
|----------------------|-------------------------------------------------------------|
| Exception | an error that happens while the program runs |
| Logic error | a mistake that gives a wrong answer without a message |
| Propagate | to pass from a function to its caller until handled |
| Tuple form | `except (A, B):`, one block for several exceptions |
| Custom exception | your own class that inherits from `Exception` |
| Mode / truncate | the string that tells `open()` what you will do / to empty a file |
| Binary mode | reading or writing exact bytes (`b`); no encoding, no line-ending change |
| Encoding | the rule that turns characters into bytes and back (use UTF-8) |
| OSError | parent class of most file exceptions; stores `filename`, `strerror` |
| Context manager | an object with `__enter__` and `__exit__`, used by `with` |

## Algorithms and code at a glance

- **Full try:** `share(900, "4")` → try, else (`Rs 225.00 each`), finally; `"four"` → except, finally; `"0"` → finally, then a traceback. To ask again, put the `try` in a `while True:` loop with `else: break`.
- **Several exceptions:** `except KeyError:` then `except (ValueError, TypeError) as e:`; `type(e).__name__` gives the class name.
- **Custom exception with data:** `class OutOfStockError(Exception)` · `super().__init__(f"only {left} {item} left")` · `self.left = left`. Check before you change: `raise` comes before `self.stock[item] -= qty`. The handler sells `e.left`: stock 10 → 3 → 0.
- **Read safely:** `for number, line in enumerate(f, start=1):` · `strip()` · skip `""` · `try` split and `int()` **inside** the loop · `except ValueError:` report the line. `sales.txt` → lines 2 and 5 skipped, `Total: Rs 3000`.
- **Append / update:** `open("dues.txt", "a", ...)` adds `name,amount\n`; update = read into a dict, `dues["Ram"] -= 500`, then `open(..., "w")` and write all (Ram 800 → 300).
- **File exceptions:** FileNotFoundError, then OSError, then UnicodeDecodeError, then ValueError; `else: return marks`.
- **Modes:** `r` read (missing → FileNotFoundError) · `w` truncate or create · `a` keep, write at the end · `x` create only (exists → FileExistsError) · `r+` read and write, keeps the file; add `b` for bytes.
- **with:** a short `try`/`finally` that closes the file; the exception still propagates to an `except` outside it.

## Mistakes to avoid

- "Python goes back and tries the failed line again." It never does; use a loop.
- `except Exception:` above a specific clause: the specific one never runs. `except Exception: pass` hides every bug, even a NameError.
- `print("Wrong"); return None` instead of `raise`: the caller cannot use a printed message.
- Opening a file with `"w"` before reading it: the data is gone at the moment it opens. `r+` and `w+` are not the same.
- Expecting append to start a new line: end every record with `\n`.
- Thinking `with` handles the exception: it only cleans up; you still need `try`/`except`.

## Exam checklist

- I can tell a syntax error from an exception, say when `else`/`finally` run, write a tuple clause, compare `"w"` and `"x"` (Q1–Q6). *(2 marks)*
- I can explain the four parts of `try` (Q7), write a custom exception that stores a list of broken rules (Q8), explain the modes and text vs binary (Q9), and read a messy CSV, skipping bad lines (Q10). *(5 marks)*
- I can explain exception handling in full (Q11), and reading, writing, appending and updating a file with `with` and file exceptions (Q12). *(10 marks)*
- I can find five problems in a buggy file program (`roll_add.py`), repair it with `raise`, `"a"`, `with` and UTF-8, and explain why the old records are safe (Q13). *(10 marks)*
