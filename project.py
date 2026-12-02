#============================
# section 1: assignment organization
# Rebecca
#============================

def add_assignment(assignments):
    """Collect assignment information and add it to the planner."""

    name = input("Enter assignment name: ")
    course = input("Enter course name: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")
    priority = input("Enter priority (High/Medium/Low): ")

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
    """Remove a selected assignment from the planner."""

    if not assignments:
        print("No assignments to remove.")
        return

    view_assignments(assignments)

    try:
        number = int(input("Enter assignment number to remove: "))

        if 1 <= number <= len(assignments):
            removed = assignments.pop(number - 1)
            print(f"{removed['name']} removed successfully!")
        else:
            print("Invalid assignment number.")

    except ValueError:
        print("Please enter a valid number.")


def mark_completed(assignments):
    """Mark a selected assignment as completed."""

    if not assignments:
        print("No assignments found.")
        return

    view_assignments(assignments)

    try:
        number = int(input("Enter assignment number to complete: "))

        if 1 <= number <= len(assignments):
            assignments[number - 1]["completed"] = True
            print("Assignment marked as completed!")
        else:
            print("Invalid assignment number.")

    except ValueError:
        print("Please enter a valid number.")


#===============================
# section 2: course organization 
# Hunter
#===============================
def filter_by_course(assignments, course):
    """Display assignments belonging to a selected course."""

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
    """Sort assignments by their due dates."""

    sorted_assignments = sorted(
        assignments,
        key=lambda assignment: assignment["due_date"]
    )

    for assignment in sorted_assignments:
        print(
            f"{assignment['name']} - "
            f"{assignment['due_date']}"
        )

    return sorted_assignments
