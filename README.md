# Python Programming II

Notes for first-year computer students who have finished Introduction to Programming (Python I). All code is Python 3 with the standard library, except the Django overview in Unit 8.

**Class:** Bachelor's (Computer), Year I, Semester II  
**Length:** 8 units, 45 theory hours

## Files

| File | For | What it is |
|---|---|---|
| Student Notes: [PDF](<Python Programming II - Student Notes.pdf>), [Word](<Python Programming II - Student Notes.docx>) | Students | All units, with worked examples and practice questions. Answers are at the end of each unit. |
| Teacher Guide: [PDF](<Python Programming II - Teacher Guide.pdf>), [Word](<Python Programming II - Teacher Guide.docx>) | Teacher only | A plan for each session. |
| [interactive/](<interactive>) | Students and teacher | Pages that open in a web browser and work offline. |

## Giving the notes to students

Share the Student Notes PDF and the whole `interactive` folder together, and keep them side by side. The orange **Interactive** boxes in the notes link to that folder, so the links do not work without it. If a link does not open, open the file named beside it.

## Units and interactive pages

| Unit | Hours | Interactive pages |
|---|---|---|
| 1. Python Fundamentals Review | 6 | [Format specification builder](<interactive/format-specification.html>) |
| 2. Classes, Iterators, Generators, Functions and Modules | 9 | [How Python finds a method](<interactive/method-lookup.html>)<br>[Generators that pause and go on](<interactive/generator-pause.html>) |
| 3. Exception Handling and File Handling | 5 | [Paths through try, except, else and finally](<interactive/try-except-flow.html>) |
| 4. Data Structures, Functions and Collections | 5 | [A comprehension and its loop](<interactive/comprehension-loop.html>) |
| 5. Writing GUIs in Python (Tkinter) | 5 | [Events, handlers and the event loop](<interactive/event-loop.html>) |
| 6. Python SQL Database Access | 5 | [Commit and rollback](<interactive/transaction.html>) |
| 7. Network Programming | 4 | [A client and a server talk](<interactive/client-server.html>) |
| 8. Regular Expressions, Threads and Django Overview | 6 | [Regex tester, step by step](<interactive/regex-tester.html>)<br>[A race between two threads](<interactive/race-condition.html>) |

## Good to know

- Database examples use SQLite, which comes with Python. The MySQL code was not run.
- Nothing was run on Windows. Before class, try the Tkinter, socket and Django examples on a lab PC.
- `.venv/` is only for checking the Django examples; do not give that folder to students.

## Changing the notes

Edit the source files, not the Word or PDF files: the next build replaces those.

- `units/unit-NN.md`: the notes and answers for one unit
- `teacher/unit-NN.md`: the teacher guide for one unit
- `course.json`: the course details and settings

Then run these from this folder (the example checks Unit 1):

```bash
.venv/bin/python units/unit-01.verify.py   # check the examples and answers
python3 ~/.agents/skills/syllabus-to-notes/scripts/check_unit.py course.json 1
python3 ~/.agents/skills/syllabus-to-notes/scripts/build.py course.json
```

These commands need the `syllabus-to-notes` skill, so they work only on a computer that has it.
