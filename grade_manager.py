students = []


def get_grade(mark):
    """Return letter grade A-E for an inclusive mark between 0 and 100."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def format_number(value):
    """Format whole numbers without decimals and other floats to 1 decimal place."""
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.1f}"


def add_student():
    """Prompt for a student name and valid mark (0-100) without crashing."""
    while True:
        name = input("Enter student name: ").strip()
        if not name:
            print("Invalid input: name cannot be empty. Please try again.")
            continue
        break

    while True:
        raw_mark = input("Enter mark (0-100): ").strip()
        if not raw_mark:
            print("Invalid input: mark cannot be empty. Enter a number from 0 to 100.")
            continue
        try:
            mark = float(raw_mark)
        except ValueError:
            print(f"Invalid input '{raw_mark}': please enter a numeric mark.")
            continue

        if mark < 0 or mark > 100:
            print(f"Invalid mark ({format_number(mark)}): mark must be between 0 and 100.")
            continue

        students.append({"name": name, "mark": mark})
        print(f"Added {name} with mark {format_number(mark)} (Grade {get_grade(mark)}).")
        break


def show_results():
    """Print an aligned results table plus class average, highest, and lowest mark."""
    if not students:
        print("No student records available yet. Choose 'add' to enter students first.")
        return

    rows = []
    marks = []
    for entry in students:
        mark = entry["mark"]
        grade = get_grade(mark)
        rows.append((entry["name"], format_number(mark), grade))
        marks.append(mark)

    name_width = max(len("Name"), *(len(r[0]) for r in rows))
    mark_width = max(len("Mark"), *(len(r[1]) for r in rows))
    grade_width = max(len("Grade"), *(len(r[2]) for r in rows))

    print()
    print(f"{'Name':<{name_width}}  {'Mark':>{mark_width}}  {'Grade':<{grade_width}}")
    for name, mark_str, grade in rows:
        print(f"{name:<{name_width}}  {mark_str:>{mark_width}}  {grade:<{grade_width}}")

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print(f"Average: {average:.1f}")
    print(f"Highest: {format_number(highest)} Lowest: {format_number(lowest)}")
    print()


def main():
    """Run the interactive menu loop."""
    while True:
        choice = input("\nMenu - [add] student | [show] results | [quit]: ").strip().lower()
        if choice in ("add", "a"):
            add_student()
        elif choice in ("show", "s"):
            show_results()
        elif choice in ("quit", "q", "exit"):
            print("Exiting Grade Manager. Goodbye!")
            break
        else:
            print("Invalid menu option. Please enter 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()