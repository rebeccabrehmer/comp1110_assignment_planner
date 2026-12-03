"""Tests for the Assignment Planner.

COMP 1110 - Fall 2026
Hunter Atkinson and Rebecca Brehmer

Run with: pytest test_project.py
"""

from project import (
    add_assignment,
    view_assignments,
    remove_assignment,
    mark_completed,
    valid_date,
    calculate_progress,
    filter_by_course,
    sort_by_due_date,
    get_upcoming,
    get_overdue,
    save_assignments,
    load_assignments
)


# ==========================================
# REBECCA'S SECTION: ASSIGNMENT MANAGEMENT
# ==========================================


def test_add_assignment():
    """Test adding valid and invalid assignments."""
    assignments = []

    # Add the first assignment.
    assert add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    ) == True

    assert len(assignments) == 1

    assert assignments[0] == {
        "name": "Math Homework",
        "course": "MATH 1100",
        "due_date": "2026-12-05",
        "priority": "High",
        "completed": False
    }

    # Add another assignment.
    assert add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    ) == True

    assert len(assignments) == 2

    # Test an empty assignment name.
    assert add_assignment(
        assignments, "",
        "COMP 1110", "2026-12-08", "High"
    ) == False

    # Test an empty course name.
    assert add_assignment(
        assignments, "Final Project",
        "", "2026-12-08", "High"
    ) == False

    # Test an invalid priority.
    assert add_assignment(
        assignments, "Quiz",
        "COMP 1110", "2026-12-08", "Urgent"
    ) == False

    # Test an invalid date.
    assert add_assignment(
        assignments, "Quiz",
        "COMP 1110", "2026-02-30", "Low"
    ) == False

    # Test an invalid separator in the assignment name.
    assert add_assignment(
        assignments, "Quiz|Project",
        "COMP 1110", "2026-12-08", "Low"
    ) == False

    # Test an invalid separator in the course name.
    assert add_assignment(
        assignments, "Quiz",
        "COMP|1110", "2026-12-08", "Low"
    ) == False

    # Invalid assignments should not be added.
    assert len(assignments) == 2


def test_view_assignments():
    """Test displaying assignments and an empty list."""
    assignments = []

    # Test an empty planner.
    assert view_assignments(assignments) == "No assignments found."

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    assignments[1]["completed"] = True

    result = view_assignments(assignments)

    # Check that assignment information is displayed.
    assert "Assignment 1" in result
    assert "Assignment 2" in result
    assert "Name: Math Homework" in result
    assert "Name: Final Project" in result
    assert "Course: MATH 1100" in result
    assert "Course: COMP 1110" in result
    assert "Due Date: 2026-12-05" in result
    assert "Due Date: 2026-12-08" in result
    assert "Priority: High" in result
    assert "Priority: Medium" in result
    assert "Status: Incomplete" in result
    assert "Status: Completed" in result


def test_remove_assignment():
    """Test removing assignments and invalid selections."""
    assignments = []

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    # Remove the second assignment.
    removed = remove_assignment(assignments, 2)

    assert removed["name"] == "Final Project"
    assert len(assignments) == 1
    assert assignments[0]["name"] == "Math Homework"

    # Test invalid assignment numbers.
    assert remove_assignment(assignments, 99) == None
    assert remove_assignment(assignments, 0) == None
    assert remove_assignment(assignments, -1) == None
    assert len(assignments) == 1

    # Remove the only remaining assignment.
    removed = remove_assignment(assignments, 1)

    assert removed["name"] == "Math Homework"
    assert assignments == []

    # Test removing from an empty list.
    assert remove_assignment(assignments, 1) == None


def test_mark_completed():
    """Test marking assignments as completed."""
    assignments = []

    # Test an empty planner.
    assert mark_completed(assignments, 1) == False

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    # Assignments should begin as incomplete.
    assert assignments[0]["completed"] == False
    assert assignments[1]["completed"] == False

    # Complete the first assignment.
    assert mark_completed(assignments, 1) == True
    assert assignments[0]["completed"] == True
    assert assignments[1]["completed"] == False

    # Test invalid assignment numbers.
    assert mark_completed(assignments, 0) == False
    assert mark_completed(assignments, 99) == False
    assert mark_completed(assignments, -1) == False
    assert assignments[1]["completed"] == False

    # Complete the last assignment.
    assert mark_completed(assignments, 2) == True
    assert assignments[1]["completed"] == True

    # Test an already completed assignment.
    assert mark_completed(assignments, 2) == True
    assert assignments[1]["completed"] == True

    # Test completing the only assignment in a list.
    single_assignment = []

    add_assignment(
        single_assignment, "Quiz",
        "COMP 1110", "2026-12-08", "Low"
    )

    assert mark_completed(single_assignment, 1) == True
    assert single_assignment[0]["completed"] == True


# ==========================================
# REBECCA'S SECTION: DATE VALIDATION
# ==========================================


def test_valid_date():
    """Test valid dates, boundary dates, and invalid dates."""

    # Typical valid dates.
    assert valid_date("2026-12-08") == True
    assert valid_date("2026-06-15") == True

    # Boundary dates.
    assert valid_date("2026-01-01") == True
    assert valid_date("2026-12-31") == True

    # Test leap years.
    assert valid_date("2028-02-29") == True
    assert valid_date("2000-02-29") == True
    assert valid_date("1900-02-29") == False
    assert valid_date("2026-02-29") == False

    # Invalid months and days.
    assert valid_date("2026-13-01") == False
    assert valid_date("2026-00-01") == False
    assert valid_date("2026-02-30") == False
    assert valid_date("2026-04-31") == False
    assert valid_date("2026-12-00") == False
    assert valid_date("0000-01-01") == False

    # Invalid date formats.
    assert valid_date("12-08-2026") == False
    assert valid_date("2026/12/08") == False
    assert valid_date("2026-1-5") == False
    assert valid_date("2026-AA-08") == False
    assert valid_date("December 8") == False
    assert valid_date("") == False


# ==========================================
# REBECCA'S SECTION: PROGRESS TRACKING
# ==========================================


def test_calculate_progress():
    """Test completion percentages and empty assignment lists."""
    assignments = []

    # Test an empty planner.
    assert calculate_progress(assignments) == (0, 0, 0, 0)

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    add_assignment(
        assignments, "Python Worksheet",
        "COMP 1110", "2026-12-04", "Low"
    )

    add_assignment(
        assignments, "Math Quiz",
        "MATH 1100", "2026-12-06", "High"
    )

    # No assignments completed.
    assert calculate_progress(assignments) == (4, 0, 4, 0)

    assignments[0]["completed"] = True

    # One of four assignments completed.
    assert calculate_progress(assignments) == (4, 1, 3, 25)

    assignments[1]["completed"] = True

    # Half of the assignments completed.
    assert calculate_progress(assignments) == (4, 2, 2, 50)

    assignments[2]["completed"] = True

    # Three of four assignments completed.
    assert calculate_progress(assignments) == (4, 3, 1, 75)

    assignments[3]["completed"] = True

    # All assignments completed.
    assert calculate_progress(assignments) == (4, 4, 0, 100)


# ==========================================
# HUNTER'S SECTION: COURSE ORGANIZATION
# ==========================================


def test_filter_by_course():
    """Test filtering assignments by course."""
    assignments = []

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    add_assignment(
        assignments, "Python Worksheet",
        "COMP 1110", "2026-12-04", "Low"
    )

    # Test a course with multiple assignments.
    result = filter_by_course(assignments, "COMP 1110")

    assert len(result) == 2
    assert result[0]["name"] == "Final Project"
    assert result[1]["name"] == "Python Worksheet"

    # Test lowercase input.
    assert filter_by_course(
        assignments, "comp 1110"
    ) == result

    # Test a course with one assignment.
    assert len(filter_by_course(
        assignments, "MATH 1100"
    )) == 1

    # Test a course that does not exist.
    assert filter_by_course(
        assignments, "ENGL 1100"
    ) == []

    # Test an empty course name.
    assert filter_by_course(assignments, "") == []

    # Test an empty list.
    assert filter_by_course([], "COMP 1110") == []

    # Filtering should not change the original list.
    assert len(assignments) == 3


def test_sort_by_due_date():
    """Test sorting assignments from earliest to latest."""
    assignments = []

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "High"
    )

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "Medium"
    )

    add_assignment(
        assignments, "Python Worksheet",
        "COMP 1110", "2026-12-04", "Low"
    )

    result = sort_by_due_date(assignments)

    # Check the sorted order.
    assert result[0]["name"] == "Python Worksheet"
    assert result[1]["name"] == "Math Homework"
    assert result[2]["name"] == "Final Project"

    # Check that the original order is unchanged.
    assert assignments[0]["name"] == "Final Project"
    assert assignments[1]["name"] == "Math Homework"
    assert assignments[2]["name"] == "Python Worksheet"

    # Test an empty list.
    assert sort_by_due_date([]) == []

    # Test a list with one assignment.
    assert sort_by_due_date(
        [assignments[0]]
    ) == [assignments[0]]

    # Test two assignments with the same deadline.
    add_assignment(
        assignments, "Math Quiz",
        "MATH 1100", "2026-12-05", "High"
    )

    result = sort_by_due_date(assignments)

    assert result[1]["name"] == "Math Homework"
    assert result[2]["name"] == "Math Quiz"


# ==========================================
# HUNTER'S SECTION: DEADLINE MANAGEMENT
# ==========================================


def test_get_upcoming():
    """Test finding incomplete assignments within a date range."""
    assignments = []

    add_assignment(
        assignments, "Due Today",
        "COMP 1110", "2026-12-01", "High"
    )

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "Medium"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "High"
    )

    add_assignment(
        assignments, "Future Assignment",
        "COMP 1110", "2026-12-09", "Low"
    )

    add_assignment(
        assignments, "Past Assignment",
        "COMP 1110", "2026-11-30", "High"
    )

    add_assignment(
        assignments, "Completed Quiz",
        "COMP 1110", "2026-12-04", "Low"
    )

    assignments[5]["completed"] = True

    result = get_upcoming(
        assignments, "2026-12-01", "2026-12-08"
    )

    # Check typical and boundary deadlines.
    assert len(result) == 3
    assert assignments[0] in result
    assert assignments[1] in result
    assert assignments[2] in result

    # Exclude past, future, and completed assignments.
    assert assignments[3] not in result
    assert assignments[4] not in result
    assert assignments[5] not in result

    # Test an empty planner.
    assert get_upcoming(
        [], "2026-12-01", "2026-12-08"
    ) == []

    # Test a date range with no upcoming assignments.
    assert get_upcoming(
        assignments, "2027-01-01", "2027-01-08"
    ) == []

    # Test a date range containing only one day.
    assert get_upcoming(
        assignments, "2026-12-01", "2026-12-01"
    ) == [assignments[0]]


def test_get_overdue():
    """Test finding incomplete assignments with past deadlines."""
    assignments = []

    add_assignment(
        assignments, "Overdue Homework",
        "MATH 1100", "2026-11-30", "High"
    )

    add_assignment(
        assignments, "Due Today",
        "COMP 1110", "2026-12-01", "Medium"
    )

    add_assignment(
        assignments, "Future Project",
        "COMP 1110", "2026-12-08", "High"
    )

    add_assignment(
        assignments, "Completed Quiz",
        "COMP 1110", "2026-11-29", "Low"
    )

    assignments[3]["completed"] = True

    result = get_overdue(assignments, "2026-12-01")

    # Only the incomplete past assignment is overdue.
    assert len(result) == 1
    assert assignments[0] in result

    # Exclude assignments due today or in the future.
    assert assignments[1] not in result
    assert assignments[2] not in result

    # Exclude completed assignments.
    assert assignments[3] not in result

    # Test an empty planner.
    assert get_overdue([], "2026-12-01") == []

    # Test when no assignments are overdue.
    assert get_overdue(
        assignments, "2026-11-01"
    ) == []


# ==========================================
# HUNTER'S SECTION: FILE MANAGEMENT
# ==========================================


def test_save_assignments():
    """Test saving assignment information to a text file."""
    assignments = []

    add_assignment(
        assignments, "Math Homework",
        "MATH 1100", "2026-12-05", "High"
    )

    add_assignment(
        assignments, "Final Project",
        "COMP 1110", "2026-12-08", "Medium"
    )

    assignments[1]["completed"] = True

    # Use a separate file for testing.
    file_name = "test_saved_assignments.txt"

    assert save_assignments(assignments, file_name) == True

    # Read the saved information.
    file = open(file_name, "r")
    contents = file.read()
    file.close()

    # Check that the information was saved correctly.
    assert contents == (
        "Math Homework|MATH 1100|2026-12-05|High|False\n"
        "Final Project|COMP 1110|2026-12-08|Medium|True\n"
    )

    # Test saving an empty list.
    assert save_assignments([], file_name) == True

    file = open(file_name, "r")
    contents = file.read()
    file.close()

    assert contents == ""


def test_load_assignments():
    """Test loading valid, empty, and invalid saved files."""
    file_name = "test_loaded_assignments.txt"

    # Create a file containing valid assignment information.
    file = open(file_name, "w")

    file.write(
        "Math Homework|MATH 1100|2026-12-05|High|False\n"
    )

    file.write(
        "Final Project|COMP 1110|2026-12-08|Medium|True\n"
    )

    file.close()

    assignments = load_assignments(file_name)

    # Check that both assignments were loaded.
    assert len(assignments) == 2

    assert assignments[0] == {
        "name": "Math Homework",
        "course": "MATH 1100",
        "due_date": "2026-12-05",
        "priority": "High",
        "completed": False
    }

    assert assignments[1] == {
        "name": "Final Project",
        "course": "COMP 1110",
        "due_date": "2026-12-08",
        "priority": "Medium",
        "completed": True
    }

    # Test an empty saved file.
    file = open(file_name, "w")
    file.close()

    assert load_assignments(file_name) == []

    # Test an incorrectly formatted file.
    file = open(file_name, "w")
    file.write("Invalid assignment information\n")
    file.close()

    assert load_assignments(file_name) == None

    # Test an invalid saved date.
    file = open(file_name, "w")
    file.write(
        "Quiz|COMP 1110|2026-02-30|High|False\n"
    )
    file.close()

    assert load_assignments(file_name) == None

    # Test an invalid saved priority.
    file = open(file_name, "w")
    file.write(
        "Quiz|COMP 1110|2026-12-08|Urgent|False\n"
    )
    file.close()

    assert load_assignments(file_name) == None

    # Test an invalid completion status.
    file = open(file_name, "w")
    file.write(
        "Quiz|COMP 1110|2026-12-08|High|Maybe\n"
    )
    file.close()

    assert load_assignments(file_name) == None

    # Leave the test file empty.
    file = open(file_name, "w")
    file.close()
