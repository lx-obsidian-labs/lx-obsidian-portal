# Python fundamentals — Manim micro-lessons

A first batch of short, text-led animated lessons for the Junior Developer programme.

## Scope

This folder is a standalone video-production source set. It does not replace the existing Obsidian Learn platform, change enrolment or assessment flows, or alter the academy API.

The first batch contains eight independent Manim scenes:

1. Variables
2. Basic data types
3. Operators
4. Strings
5. Conditions
6. Loops
7. Functions
8. Lists

Each scene is designed to render as a separate short clip with a consistent dark LX visual style, readable code examples and an on-screen takeaway. Narration/TTS is deliberately not wired in; that integration remains pending.

## Requirements

- Python 3.10+
- Manim Community Edition 0.19.0

Install in a virtual environment:

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Render

From this directory:

```bash
manim -pqh python_fundamentals.py PythonVariables
manim -pqh python_fundamentals.py PythonDataTypes
manim -pqh python_fundamentals.py PythonOperators
manim -pqh python_fundamentals.py PythonStrings
manim -pqh python_fundamentals.py PythonConditionals
manim -pqh python_fundamentals.py PythonLoops
manim -pqh python_fundamentals.py PythonFunctions
manim -pqh python_fundamentals.py PythonLists
```

Use `-pql` for quick low-quality previews. Rendered files are written to Manim's `media/videos` output directory.

## Production notes

- Review every rendered clip for text fit and pacing before publishing.
- Keep each exported clip independent so it can be reordered in the course.
- Add captions and TTS only after the narration provider and timing approach are confirmed.
- These scripts are source material; no rendered MP4 files are committed yet.
