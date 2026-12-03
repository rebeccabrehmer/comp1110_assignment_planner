# Assignment Planner

#### Interactive app: Coming soon
#### Team: Hunter Atkinson and Rebecca Brehmer — COMP 1110, Fall 2026
#### Repository: https://github.com/rebeccabrehmer/comp1110_assignment_planner

## Description

The Assignment Planner is a Python program designed to help university students organize their coursework and manage deadlines. Students can add, view, remove, and complete assignments while keeping track of their courses, due dates, and priorities.

The program allows users to filter assignments by course, sort them by deadline, view upcoming and overdue assignments, and calculate their completion progress. Assignment information is saved to a text file so users can access it again when they reopen the program.

## The files

### project.py

Contains the main program and its functions.

- `main()` — Runs the interactive menu and handles user input.
- `add_assignment()` — Adds a new assignment.
- `view_assignments()` — Formats assignment information for display.
- `remove_assignment()` — Removes a selected assignment.
- `mark_completed()` — Marks an assignment as completed.
- `valid_date()` — Checks whether a date is valid.
- `calculate_progress()` — Calculates assignment completion statistics.
- `filter_by_course()` — Finds assignments for a selected course.
- `sort_by_due_date()` — Sorts assignments by deadline.
- `get_upcoming()` — Finds upcoming incomplete assignments.
- `get_overdue()` — Finds overdue incomplete assignments.
- `save_assignments()` — Saves assignments to a text file.
- `load_assignments()` — Loads previously saved assignments.

### test_project.py

Contains twelve automated tests using pytest and assert statements.

- `test_add_assignment()` — Checks valid and invalid assignment creation.
- `test_view_assignments()` — Checks assignment formatting and empty lists.
- `test_remove_assignment()` — Checks removal and invalid selections.
- `test_mark_completed()` — Checks completion status changes.
- `test_valid_date()` — Checks valid dates, invalid dates, and leap years.
- `test_calculate_progress()` — Checks completion totals and percentages.
- `test_filter_by_course()` — Checks course matching.
- `test_sort_by_due_date()` — Checks deadline order and identical deadlines.
- `test_get_upcoming()` — Checks upcoming deadlines and date boundaries.
- `test_get_overdue()` — Checks overdue and completed assignments.
- `test_save_assignments()` — Checks saved file contents.
- `test_load_assignments()` — Checks valid, empty, and invalid files.

### requirements.txt

Contains pytest, which is required to run the automated tests.

### assignments.txt

Stores assignment information between program sessions.

## Design decisions

We chose to represent each assignment using a dictionary because assignments contain several related values. Dictionary keys make information such as course names, deadlines, and completion status easy to access and update. We considered using a class but decided dictionaries were simpler and more familiar.

We store the dictionaries in a list because assignments can be added or removed. Lists also allow us to loop through assignments when filtering courses and checking deadlines.

We use tuples containing deadlines and original list indexes to sort assignments. This allows assignments with identical deadlines to remain in their original order.

We originally considered using JSON but switched to a text file because it follows the file-handling methods taught in class. Assignment values are separated using the pipe character. Optional filename parameters allow us to test saving and loading without overwriting real assignments.

Dates are stored as YYYY-MM-DD strings so they can be compared chronologically without using the datetime library.

Following the Week 12 project example, we keep user input and output inside main(). The remaining functions receive parameters and return results, making them easier to test.

## Team contributions

**Rebecca Brehmer** — Assignment creation, display, removal, completion tracking, date validation, progress calculations, and corresponding tests.

**Hunter Atkinson** — Course filtering, deadline sorting, upcoming and overdue assignments, file management, the main menu, and corresponding tests.

Both members contribute to testing, documentation, and integration.

## How to run it

Install the requirements:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python3 project.py
```

## How to run the tests

```bash
pytest test_project.py
```

## Manual test plan

| Test | Expected result |
|---|---|
| Add a valid assignment | Assignment is added |
| Enter an invalid date | Error message appears |
| View an empty planner | No assignments found |
| Remove an invalid assignment number | Error message appears |
| Complete an assignment | Status changes to completed |
| Filter by course | Matching assignments appear |
| Sort by deadline | Earliest deadline appears first |
| Check upcoming and overdue assignments | Correct assignments appear |
| Calculate progress | Correct totals and percentage appear |
| Save, exit, and reopen | Saved assignments are loaded |
| Enter an invalid menu option | Error message appears |

## Limitations

Users must manually enter today's date and the end date when checking upcoming deadlines. The program does not send automatic reminders.

## Sources

- COMP 1110 lecture notes, Weeks 3–12.
- Week 12 — Building a Group Project, Step by Step (Pokémon Battle Helper).
