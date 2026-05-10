"""
Grade Tracker - A simple CLI app to manage student grades
Author: Raveendran A.
"""

import json
import os

DATA_FILE = "grades.json"


# ---------- File helpers ----------

def load_data():
    """Load grades from the JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}


def save_data(data):
    """Save grades to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ---------- Grade logic ----------

def add_subject(data, subject, grade):
    """Add or update a subject grade."""
    try:
        grade = float(grade)
        if not (0 <= grade <= 100):
            print("  Grade must be between 0 and 100.")
            return
        data[subject] = grade
        save_data(data)
        print(f"  Saved: {subject} -> {grade}")
    except ValueError:
        print("  Invalid grade. Please enter a number.")


def delete_subject(data, subject):
    """Remove a subject from the tracker."""
    if subject in data:
        del data[subject]
        save_data(data)
        print(f"  Deleted: {subject}")
    else:
        print(f"  Subject '{subject}' not found.")


def get_letter_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 75:
        return "A"
    elif score >= 65:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"


def view_all(data):
    """Display all subjects with grades and GPA."""
    if not data:
        print("  No subjects added yet.")
        return

    print()
    print(f"  {'Subject':<25} {'Score':>7}  {'Grade':>6}")
    print("  " + "-" * 42)

    for subject, score in sorted(data.items()):
        letter = get_letter_grade(score)
        print(f"  {subject:<25} {score:>7.1f}  {letter:>6}")

    avg = sum(data.values()) / len(data)
    letter = get_letter_grade(avg)
    print("  " + "-" * 42)
    print(f"  {'AVERAGE':<25} {avg:>7.1f}  {letter:>6}")
    print()


def view_summary(data):
    """Show a short performance summary."""
    if not data:
        print("  No subjects added yet.")
        return

    scores = list(data.values())
    avg = sum(scores) / len(scores)
    best_sub = max(data, key=data.get)
    worst_sub = min(data, key=data.get)

    print()
    print(f"  Total subjects : {len(data)}")
    print(f"  Average score  : {avg:.1f}  ({get_letter_grade(avg)})")
    print(f"  Highest        : {best_sub} ({data[best_sub]:.1f})")
    print(f"  Lowest         : {worst_sub} ({data[worst_sub]:.1f})")
    print()


# ---------- Menu ----------

def print_menu():
    print()
    print("  ╔══════════════════════════════╗")
    print("  ║       GRADE TRACKER  📚      ║")
    print("  ╠══════════════════════════════╣")
    print("  ║  1. View all grades          ║")
    print("  ║  2. Add / update a grade     ║")
    print("  ║  3. Delete a subject         ║")
    print("  ║  4. View summary             ║")
    print("  ║  5. Exit                     ║")
    print("  ╚══════════════════════════════╝")
    print()


def main():
    data = load_data()

    while True:
        print_menu()
        choice = input("  Enter choice (1-5): ").strip()

        if choice == "1":
            view_all(data)

        elif choice == "2":
            subject = input("  Subject name: ").strip()
            if not subject:
                print("  Subject name cannot be empty.")
                continue
            grade = input(f"  Grade for {subject} (0-100): ").strip()
            add_subject(data, subject, grade)

        elif choice == "3":
            subject = input("  Subject to delete: ").strip()
            delete_subject(data, subject)

        elif choice == "4":
            view_summary(data)

        elif choice == "5":
            print("\n  Goodbye! Keep studying! 👋\n")
            break

        else:
            print("  Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
