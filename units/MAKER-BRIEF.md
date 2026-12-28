# Maker brief (Units 2-8)

You are the MAKER for one unit of student study notes. Do the work yourself; start no subagents.

Course folder: /home/anton/academic/courses/Python-II. Skill folder: /home/anton/.claude/skills/syllabus-to-notes.

1. Read course.json (`class`, `options.style_notes`, your unit's topics). Follow every style note.
2. Read UNIT-TEMPLATE.md in the skill folder and follow it exactly. Skim REVIEW-RUBRIC.md.
3. Read units/unit-01.md (approved pilot) for tone, layout and length, and units/unit-01.verify.py for the harness: it reads the code straight from the notes. Reuse that approach.
4. Write units/unit-NN.md and units/unit-NN.verify.py. Cover every syllabus topic under its id, in order.
   Plan the length before writing: body at most 160% of hours x 900 words. Cutting later is expensive.
5. Real output only. Run verify on /usr/bin/python3 (3.12) and on
   ~/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3 and .../cpython-3.15-linux-x86_64-gnu/bin/python3.
   Show 3.12 output; add a short note where newer versions differ. Verify must exit 0 on all three, write only
   in temp folders, and finish within about 60 seconds. Lab PCs run Windows: paths, newlines and install commands must suit Windows too.
6. Errors found in review of Unit 1, to avoid: calling something new that Python I (../python-I/units/) already taught;
   undefined terms; wrong Python I unit references; diagrams that omit a branch the code has; in-depth topics without a
   practice problem; check answers using facts the unit does not teach; wrong Bloom tags.
   Refer to later units only by number and topic; other units are being written in parallel, so do not cite their subsections' contents.
   The installed 3.15 is a pre-release, but do not say 3.15 is unreleased.
7. Run `python3 <skill>/scripts/check_unit.py <course>/course.json N` until 0 errors. Render-check each Mermaid diagram with mmdc into a temp folder.
   Do not edit course.json or any other unit's files.

Report in under 12 lines: words and % of budget, lint, verify on the three versions, [verify] markers left, anything the teacher must know.
