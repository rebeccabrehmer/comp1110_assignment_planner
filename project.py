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
