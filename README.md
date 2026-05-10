# 📚 Grade Tracker

A simple and clean command-line application to track and manage your subject grades — built with Python.

---

## Features

- Add or update subject grades
- View all grades with letter grade (A / B / C / D / F)
- Delete a subject
- View a performance summary (average, highest, lowest)
- Data saved automatically to a local JSON file

---

## Grade Scale

| Score       | Letter Grade |
|-------------|:------------:|
| 75 – 100    | A            |
| 65 – 74     | B            |
| 55 – 64     | C            |
| 45 – 54     | D            |
| 0  – 44     | F            |

---

## How to Run

**Requirements:** Python 3.x (no extra libraries needed)

```bash
# Clone the repository
git clone https://github.com/IT25102750AanurajeeRaveedran/Grade-Tracker.git
cd Grade-Tracker

# Run the app
python grade_tracker.py
```

---

## Demo

```
  ╔══════════════════════════════╗
  ║       GRADE TRACKER  📚      ║
  ╠══════════════════════════════╣
  ║  1. View all grades          ║
  ║  2. Add / update a grade     ║
  ║  3. Delete a subject         ║
  ║  4. View summary             ║
  ║  5. Exit                     ║
  ╚══════════════════════════════╝

  Enter choice (1-5): 1

  Subject                    Score   Grade
  ──────────────────────────────────────────
  Computer Networks           55.0       C
  Data Structures             68.5       B
  English                     91.0       A
  Mathematics                 82.5       A
  Object Oriented Programming 76.0       A
  ──────────────────────────────────────────
  AVERAGE                     74.6       B
```

---

## Running Tests

```bash
pip install pytest
python -m pytest test_grade_tracker.py -v
```

---

## Project Structure

```
Grade-Tracker/
├── grade_tracker.py      # Main application
├── test_grade_tracker.py # Unit tests
├── grades.json           # Auto-generated data file
├── .gitignore
└── README.md
```

---

## Concepts Used

- File I/O with JSON
- Functions and modular code
- Input validation and error handling
- Dictionary data structures
- Unit testing with pytest

---

## Author

**Raveendran A.** — First Year, IT — SLIIT  
GitHub: [@IT25102750AanurajeeRaveedran](https://github.com/IT25102750AanurajeeRaveedran)
