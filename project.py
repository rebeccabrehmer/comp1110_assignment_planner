"""Assignment Planner: organize assignments, track deadlines,
and monitor academic progress.

COMP 1110 - Fall 2026
Hunter Atkinson and Rebecca Brehmer
"""

FILE_NAME = "assignments.txt"


# ==========================================
# REBECCA'S SECTION: ASSIGNMENT MANAGEMENT
# ==========================================


def add_assignment(assignments, name, course, due_date, priority):
    """Add a new assignment to the planner.

    Args:
        assignments: List of assignment dictionaries.
        name: Name of the assignment.
        course: Name of the course.
        due_date: Assignment deadline.
        priority: High, Medium, or Low.

    Returns:
        True if the assignment was added, otherwise False.
    """
    if name == "" or course == "":
        return False

    if not valid_date(due_date):
        return False

    if priority not in ["High", "Medium", "Low"]:
        return False

    if "|" in name or "|" in course:
        return False

    assignment = {
        "name": name,
        "course": course,
        "due_date": due_date,
        "priority": priority,
        "completed": False
    }

    assignments.append(assignment)
    return True


def view_assignments(assignments):
    """Create a formatted display of all assignments.

    Args:
        assignments: List of assignment dictionaries.

    Returns:
        A string containing the assignment details.
    """
    if len(assignments) == 0:
        return "No assignments found."

    result = ""

    for i in range(len(assignments)):
        assignment = assignments[i]

        if assignment["completed"]:
            status = "Completed"
        else:
            status = "Incomplete"

        result = result + f"\nAssignment {i + 1}\n"
        result = result + f"Name: {assignment['name']}\n"
        result = result + f"Course: {assignment['course']}\n"
        result = result + f"Due Date: {assignment['due_date']}\n"
        result = result + f"Priority: {assignment['priority']}\n"
        result = result + f"Status: {status}\n"

    return result


def remove_assignment(assignments, choice):
    """Remove a selected assignment from the planner.

    Args:
        assignments: List of assignment dictionaries.
        choice: Assignment number selected by the user.

    Returns:
        The removed assignment, or None if the choice is invalid.
    """
    if 1 <= choice <= len(assignments):
        removed = assignments.pop(choice - 1)
        return removed

    return None


def mark_completed(assignments, choice):
    """Mark a selected assignment as completed.

    Args:
        assignments: List of assignment dictionaries.
        choice: Assignment number selected by the user.

    Returns:
        True if the assignment was completed, otherwise False.
    """
    if 1 <= choice <= len(assignments):
        assignments[choice - 1]["completed"] = True
        return True

    return False


# ==========================================
# REBECCA'S SECTION: DATE VALIDATION
# ==========================================


def valid_date(date_text):
    """Check whether a date is valid and uses YYYY-MM-DD.

    Args:
        date_text: Date entered as a string.

    Returns:
        True if the date is valid, otherwise False.
    """
    if len(date_text) != 10:
        return False

    if date_text[4] != "-" or date_text[7] != "-":
        return False

    digits = date_text[:4] + date_text[5:7] + date_text[8:]

    for character in digits:
        if character not in "0123456789":
            return False

    year = int(date_text[:4])
    month = int(date_text[5:7])
    day = int(date_text[8:])

    if year < 1 or month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]

    # February has 29 days during a leap year.
    if year % 400 == 0:
        days_in_month[1] = 29
    elif year % 4 == 0 and year % 100 != 0:
        days_in_month[1] = 29

    if day < 1 or day > days_in_month[month - 1]:
        return False

    return True


# ==========================================
# REBECCA'S SECTION: PROGRESS TRACKING
# ==========================================


def calculate_progress(assignments):
    """Calculate assignment completion progress.

    Args:
        assignments: List of assignment dictionaries.

    Returns:
        Total, completed, incomplete, and completion percentage.
    """
    total = len(assignments)
    completed = 0

    for assignment in assignments:
        if assignment["completed"]:
            completed = completed + 1

    incomplete = total - completed

    if total == 0:
        percentage = 0
    else:
        percentage = (completed / total) * 100

    return total, completed, incomplete, percentage


# ==========================================
# HUNTER'S SECTION: COURSE ORGANIZATION
# ==========================================


def filter_by_course(assignments, course):
    """Find assignments belonging to a selected course.

    Args:
        assignments: List of assignment dictionaries.
        course: Course name to search for.

    Returns:
        A list of assignments matching the course.
    """
    filtered = []

    for assignment in assignments:
        if assignment["course"].lower() == course.lower():
            filtered.append(assignment)

    return filtered


def sort_by_due_date(assignments):
    """Sort assignments from earliest to latest deadline.

    Args:
        assignments: List of assignment dictionaries.

    Returns:
        A new list of assignments sorted by due date.
    """
    pairs = []

    for i in range(len(assignments)):
        pairs.append((assignments[i]["due_date"], i))

    pairs.sort()

    sorted_assignments = []

    for due_date, index in pairs:
        sorted_assignments.append(assignments[index])

    return sorted_assignments


# ==========================================
# HUNTER'S SECTION: DEADLINE MANAGEMENT
# ==========================================


def get_upcoming(assignments, today, end_date):
    """Find incomplete assignments due within a date range.

    Args:
        assignments: List of assignment dictionaries.
        today: Current date in YYYY-MM-DD format.
        end_date: Last date of the upcoming period.

    Returns:
        A list of upcoming incomplete assignments.
    """
    upcoming = []

    for assignment in assignments:
        due_date = assignment["due_date"]

        if today <= due_date <= end_date:
            if not assignment["completed"]:
                upcoming.append(assignment)

    return upcoming


def get_overdue(assignments, today):
    """Find incomplete assignments with past deadlines.

    Args:
        assignments: List of assignment dictionaries.
        today: Current date in YYYY-MM-DD format.

    Returns:
        A list of overdue incomplete assignments.
    """
    overdue = []

    for assignment in assignments:
        if assignment["due_date"] < today:
            if not assignment["completed"]:
                overdue.append(assignment)

    return overdue


# ==========================================
# HUNTER'S SECTION: FILE MANAGEMENT
# ==========================================


def save_assignments(assignments, file_name=FILE_NAME):
    """Save assignment information to a text file.

    Args:
        assignments: List of assignment dictionaries.
        file_name: Name of the file used to save assignments.

    Returns:
        True if saving was successful, otherwise False.
    """
    try:
        file = open(file_name, "w")

        for assignment in assignments:
            name = assignment["name"]
            course = assignment["course"]
            due_date = assignment["due_date"]
            priority = assignment["priority"]
            completed = str(assignment["completed"])

            fields = [name, course, due_date, priority, completed]

            line = "|".join(fields)

            file.write(line + "\n")

        file.close()

    except OSError:
        return False

    return True


def load_assignments(file_name=FILE_NAME):
    """Load previously saved assignments from a text file.

    Args:
        file_name: Name of the file containing saved assignments.

    Returns:
        A list of saved assignments, an empty list if no file
        exists, or None if the file cannot be loaded correctly.
    """
    assignments = []

    try:
        file = open(file_name, "r")
    except FileNotFoundError:
        return assignments
    except OSError:
        return None

    for line in file:
        line = line.rstrip()

        if line == "":
            continue

        fields = line.split("|")

        if len(fields) != 5:
            file.close()
            return None

        if not valid_date(fields[2]):
            file.close()
            return None

        if fields[3] not in ["High", "Medium", "Low"]:
            file.close()
            return None

        if fields[4] == "True":
            completed = True
        elif fields[4] == "False":
            completed = False
        else:
            file.close()
            return None

        assignment = {
            "name": fields[0],
            "course": fields[1],
            "due_date": fields[2],
            "priority": fields[3],
            "completed": completed
        }

        assignments.append(assignment)

    file.close()

    return assignments


# ==========================================
# HUNTER'S SECTION: MAIN MENU
# ==========================================


def main():
    """Run the Assignment Planner and interact with the user."""
    assignments = load_assignments()

    if assignments is None:
        print("There was a problem loading the saved assignments.")
        return

    print("Welcome to the Assignment Planner!")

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

        # Add an assignment.
        if choice == "1":
            name = input("Enter assignment name: ").strip()
            course = input("Enter course name: ").strip()
            due_date = input("Enter due date (YYYY-MM-DD): ").strip()

            priority = input(
                "Enter priority (High/Medium/Low): "
            ).strip().lower()

            if priority == "high":
                priority = "High"
            elif priority == "medium":
                priority = "Medium"
            elif priority == "low":
                priority = "Low"

            if name == "" or course == "":
                print("Assignment name and course cannot be empty.")

            elif "|" in name or "|" in course:
                print("Names and courses cannot contain |.")

            elif not valid_date(due_date):
                print("Invalid date. Please use YYYY-MM-DD.")

            elif priority not in ["High", "Medium", "Low"]:
                print("Priority must be High, Medium, or Low.")

            else:
                added = add_assignment(
                    assignments, name, course, due_date, priority
                )

                if added:
                    print("Assignment added successfully!")

        # View all assignments.
        elif choice == "2":
            print(view_assignments(assignments))

        # Remove an assignment.
        elif choice == "3":
            if len(assignments) == 0:
                print("No assignments to remove.")
                continue

            print(view_assignments(assignments))

            try:
                number = int(
                    input("Enter assignment number to remove: ")
                )
            except ValueError:
                print("Please enter a valid number.")
                continue

            removed = remove_assignment(assignments, number)

            if removed is not None:
                print(f"{removed['name']} removed successfully!")
            else:
                print("Invalid assignment number.")

        # Mark an assignment as completed.
        elif choice == "4":
            if len(assignments) == 0:
                print("No assignments to mark as completed.")
                continue

            print(view_assignments(assignments))

            try:
                number = int(
                    input("Enter assignment number to complete: ")
                )
            except ValueError:
                print("Please enter a valid number.")
                continue

            if mark_completed(assignments, number):
                print("Assignment marked as completed!")
            else:
                print("Invalid assignment number.")

        # Filter assignments by course.
        elif choice == "5":
            course = input("Enter course name to filter: ").strip()

            filtered = filter_by_course(assignments, course)

            if len(filtered) == 0:
                print("No assignments found for this course.")
            else:
                print(view_assignments(filtered))

        # Sort assignments by deadline.
        elif choice == "6":
            ordered = sort_by_due_date(assignments)

            print("\nAssignments sorted by due date:")
            print(view_assignments(ordered))

        # View upcoming assignments.
        elif choice == "7":
            today = input(
                "Enter today's date (YYYY-MM-DD): "
            ).strip()

            end_date = input(
                "Enter the date seven days from today (YYYY-MM-DD): "
            ).strip()

            if not valid_date(today) or not valid_date(end_date):
                print("Invalid date. Please use YYYY-MM-DD.")

            elif end_date < today:
                print("The end date cannot be before today's date.")

            else:
                upcoming = get_upcoming(assignments, today, end_date)

                print("\nUpcoming Assignments:")

                if len(upcoming) == 0:
                    print("There are no upcoming assignments.")
                else:
                    print(view_assignments(upcoming))

        # View overdue assignments.
        elif choice == "8":
            today = input(
                "Enter today's date (YYYY-MM-DD): "
            ).strip()

            if not valid_date(today):
                print("Invalid date. Please use YYYY-MM-DD.")

            else:
                overdue = get_overdue(assignments, today)

                print("\nOverdue Assignments:")

                if len(overdue) == 0:
                    print("There are no overdue assignments.")
                else:
                    print(view_assignments(overdue))

        # Calculate assignment progress.
        elif choice == "9":
            total, completed, incomplete, percentage = (
                calculate_progress(assignments)
            )

            print("\nAssignment Progress:")
            print(f"Total assignments: {total}")
            print(f"Completed assignments: {completed}")
            print(f"Incomplete assignments: {incomplete}")
            print(f"Completion percentage: {percentage:.1f}%")

        # Save assignments.
        elif choice == "10":
            if save_assignments(assignments):
                print("Assignments saved successfully.")
            else:
                print("There was a problem saving assignments.")

        # Save and exit.
        elif choice == "11":
            if save_assignments(assignments):
                print("Assignments saved successfully.")
                print("Thank you for using the Assignment Planner!")
                break
            else:
                print("Unable to save. Please try again.")

        else:
            print("Invalid choice. Please enter a number from 1 to 11.")


if __name__ == "__main__":
    main()
