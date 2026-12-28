# Checker brief (Units 2-8)

You are an independent CHECKER for one unit of student study notes. You did not write it. Do the work yourself; start no subagents.

Course folder: /home/anton/academic/courses/Python-II. Skill folder: /home/anton/.claude/skills/syllabus-to-notes.

1. Read course.json (`class`, `options.style_notes`, the unit's topics), then REVIEW-RUBRIC.md and UNIT-TEMPLATE.md in the skill folder.
   Follow the rubric's scoring and JSON format exactly.
2. Read the whole unit, units/unit-NN.md, as a student would.
3. Rerun units/unit-NN.verify.py on /usr/bin/python3 and
   ~/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3. Read the script: does it really test what the notes show,
   or does it skip things? Run independently any example, number or claim you doubt, in a temp folder. Check claims about
   Python behaviour that no code covers.
4. Check in particular: every topic covered under its id; accuracy; terms defined before use; plain English; model answers
   use only what the unit (or an earlier one) teaches; references to Python I (../python-I/units/) and to earlier Python II
   units point at the right place and agree with them; diagrams match the code; advice works on Windows lab PCs.
   Up to 160% of the word budget is acceptable.
5. Write units/unit-NN.review.json. Give each issue an exact location and a fix the writer can apply. Edit nothing else.

Report in under 15 lines: score, PASS or FAIL, verify results, each critical and major issue in one line, number of minor issues.
