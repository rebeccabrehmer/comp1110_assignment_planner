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
