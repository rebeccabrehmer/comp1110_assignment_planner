
import json
from datetime import date, timedelta


# ==========================================
# REBECCA'S SECTION: ASSIGNMENT MANAGEMENT
# ==========================================

def add_assignment(assignments):
    """Collect assignment information and add it to the planner."""
    name = input("Enter assignment name: ").strip()
    course = input("Enter course name: ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()
    priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()

    if not name or not course:
        print("Assignment name and course cannot be empty.")
        return

    try:
        date.fromisoformat(due_date)
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    if priority not in ["High", "Medium", "Low"]:
        print("Priority must be High, Medium, or Low.")
        return

    assignment = {
        "name": name,
        "course": course,
        "due_date": due_date,
        "priority": priority,
        "completed": False
    }

    assignments.append(assignment)
    print("Assignment added successfully!")


def view_assignments(assignments):
    """Display all assignments and their details."""
    if not assignments:
        print("No assignments found.")
        return

    for index, assignment in enumerate(assignments, start=1):
        if assignment["completed"]:
            status = "Completed"
        else:
            status = "Incomplete"

        print(f"\nAssignment {index}")
        print(f"Name: {assignment['name']}")
        print(f"Course: {assignment['course']}")
        print(f"Due Date: {assignment['due_date']}")
        print(f"Priority: {assignment['priority']}")
        print(f"Status: {status}")


def remove_assignment(assignments):
    """Remove an assignment selected by the user."""
    if not assignments:
        print("No assignments to remove.")
        return

    view_assignments(assignments)

    try:
        choice = int(input("Enter assignment number to remove: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= choice <= len(assignments):
        removed = assignments.pop(choice - 1)
        print(f"{removed['name']} removed successfully!")
    else:
        print("Invalid assignment number.")


def mark_completed(assignments):
    """Mark a selected assignment as completed."""
    if not assignments:
        print("No assignments to mark as completed.")
        return

    view_assignments(assignments)

    try:
        choice = int(input("Enter assignment number to complete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= choice <= len(assignments):
        assignments[choice - 1]["completed"] = True
        print("Assignment marked as completed!")
    else:
        print("Invalid assignment number.")


# ==========================================
# HUNTER'S SECTION: COURSE ORGANIZATION
# ==========================================

def filter_by_course(assignments, course):
    """Return and display assignments belonging to a course."""
    filtered = []

    for assignment in assignments:
        if assignment["course"].lower() == course.lower():
            filtered.append(assignment)

    if not filtered:
        print("No assignments found for this course.")
    else:
        view_assignments(filtered)

    return filtered


def sort_by_due_date(assignments):
    """Return assignments sorted by due date."""
    sorted_assignments = sorted(
        assignments,
        key=lambda assignment: assignment["due_date"]
    )

    print("\nAssignments sorted by due date:")

    if not sorted_assignments:
        print("No assignments found.")
    else:
        for assignment in sorted_assignments:
            print(
                f"{assignment['name']} - "
                f"{assignment['due_date']}"
            )

    return sorted_assignments


# ==========================================
# HUNTER'S SECTION: DEADLINE MANAGEMENT
# ==========================================

def get_upcoming(assignments):
    """Find incomplete assignments due within the next seven days."""
    today = date.today()
    upcoming = []

    for assignment in assignments:
        due_date = date.fromisoformat(assignment["due_date"])

        if (today <= due_date <= today + timedelta(days=7)
                and not assignment["completed"]):
            upcoming.append(assignment)

    print("\nUpcoming Assignments:")

    if not upcoming:
        print("There are no upcoming assignments.")
    else:
        for assignment in upcoming:
            print(
                f"{assignment['name']} - "
                f"{assignment['course']} - "
                f"Due: {assignment['due_date']}"
            )

    return upcoming


def get_overdue(assignments):
    """Find incomplete assignments with past due dates."""
    today = date.today()
    overdue = []

    for assignment in assignments:
        due_date = date.fromisoformat(assignment["due_date"])

        if due_date < today and not assignment["completed"]:
            overdue.append(assignment)

    print("\nOverdue Assignments:")

    if not overdue:
        print("There are no overdue assignments.")
    else:
        for assignment in overdue:
            print(
                f"{assignment['name']} - "
                f"{assignment['course']} - "
                f"Due: {assignment['due_date']}"
            )

    return overdue


# ==========================================
# HUNTER'S SECTION: PROGRESS TRACKING
# ==========================================

def calculate_progress(assignments):
    """Calculate and display assignment completion progress."""
    total = len(assignments)

    if total == 0:
        print("No assignments available to calculate progress.")
        return 0

    completed = 0

    for assignment in assignments:
        if assignment["completed"]:
            completed += 1

    percentage = (completed / total) * 100

    print("\nAssignment Progress:")
    print(f"Total assignments: {total}")
    print(f"Completed assignments: {completed}")
    print(f"Incomplete assignments: {total - completed}")
    print(f"Completion percentage: {percentage:.1f}%")

    return percentage


# ==========================================
# HUNTER'S SECTION: FILE MANAGEMENT
# ==========================================

def save_assignments(assignments):
    """Save assignments to a JSON file."""
    try:
        with open("assignments.json", "w", encoding="utf-8") as file:
            json.dump(assignments, file, indent=4)

        print("Assignments saved successfully.")

    except OSError:
        print("There was a problem saving the assignments.")


def load_assignments():
    """Load assignments from a JSON file."""
    try:
        with open("assignments.json", "r", encoding="utf-8") as file:
            assignments = json.load(file)

        if not isinstance(assignments, list):
            print("The saved file has an invalid format.")
            return []

        print("Assignments loaded successfully.")
        return assignments

    except FileNotFoundError:
        print("No saved assignments found. Starting with an empty planner.")
        return []

    except (json.JSONDecodeError, OSError):
        print("There was a problem loading the assignments.")
        return []


# ==========================================
# HUNTER'S SECTION: MAIN MENU
# ==========================================

def main():
    """Run the assignment planner menu."""
    assignments = load_assignments()

    while True:
        print("\n===== ASSIGNMENT PLANNER =====")
        print("1. Add assignment")
        print("2. View assignments")
        print("3. Remove assignment")
        print("4. Mark assignment as completed")
        print("5. Filter assignments by course")
        print("6. Sort assignments by due date")
        print("7. View upcoming assignments")
        print("8. View overdue assignments")
        print("9. Calculate progress")
        print("10. Save assignments")
        print("11. Exit")

        choice = input("Choose an option (1-11): ").strip()

        if choice == "1":
            add_assignment(assignments)

        elif choice == "2":
            view_assignments(assignments)

        elif choice == "3":
            remove_assignment(assignments)

        elif choice == "4":
            mark_completed(assignments)

        elif choice == "5":
            course = input("Enter course name to filter: ").strip()
            filter_by_course(assignments, course)

        elif choice == "6":
            sort_by_due_date(assignments)

        elif choice == "7":
            get_upcoming(assignments)

        elif choice == "8":
            get_overdue(assignments)

        elif choice == "9":
            calculate_progress(assignments)

        elif choice == "10":
            save_assignments(assignments)

        elif choice == "11":
            save_assignments(assignments)
            print("Thank you for using the Assignment Planner!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 11.")


if __name__ == "__main__":
    main()
