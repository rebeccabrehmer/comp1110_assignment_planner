# Assignment Planner

#### Interactive app: Coming soon
#### Team: Hunter Atkinson and Rebecca Brehmer — COMP 1110, Fall 2026
#### Repository: https://github.com/rebeccabrehmer/comp1110_assignment_planner

## Description

The Assignment Planner is a Python-based program designed to help university students organize and keep track of their coursework. University students often have multiple assignments, quizzes, projects, and exams across different courses. Keeping track of deadlines and prioritizing tasks can become overwhelming, which can lead to missed deadlines and disorganized schedules.

Our program allows users to add assignments, organize them by course and due date, set priority levels, and track whether tasks have been completed. Users can also view all their assignments, filter assignments by course, identify upcoming and overdue deadlines, and calculate their overall assignment completion progress.

The program uses an interactive menu that allows users to select different options. Assignment information is saved to a text file so that users can access their assignments again after closing and reopening the program.

## The files

### project.py

Contains the main program and the functions used to operate the Assignment Planner.

- `add_assignment()` — Creates a dictionary containing assignment information and adds it to the list.
- `view_assignments()` — Returns a formatted display of all assignment details.
- `remove_assignment()` — Removes a selected assignment from the list.
- `mark_completed()` — Changes an assignment's completion status to True.
- `filter_by_course()` — Returns assignments belonging to a selected course.
- `sort_by_due_date()` — Returns assignments ordered from earliest to latest deadline.
- `valid_date()` — Checks whether a date is valid and follows the YYYY-MM-DD format.
- `get_upcoming()` — Returns incomplete assignments due within a selected date range.
- `get_overdue()` — Returns incomplete assignments with deadlines before today's date.
- `calculate_progress()` — Calculates the total, completed, and incomplete assignments, along with the completion percentage.
- `save_assignments()` — Writes assignment information to a text file.
- `load_assignments()` — Reads saved assignment information and rebuilds the assignment list.
- `main()` — Runs the menu, collects user input, calls functions, and displays results.

### test_project.py

Contains the planned pytest tests for the functions in project.py. The tests will use assert statements to check typical, boundary, and invalid inputs.

### requirements.txt

Lists the packages needed for the project. The planner does not require external libraries, but pytest is required to run the automated tests.

### assignments.txt

Stores assignment information between program sessions. Each line represents one assignment, with its information separated by the | character. The file is initially empty and is updated when the user saves or exits the program.

## Design decisions

### Dictionaries

We chose dictionaries to represent individual assignments because each assignment contains several related pieces of information. Descriptive keys such as name, course, due_date, priority, and completed make the information easier to access and update. We originally considered using a class but decided dictionaries were more appropriate because we understood them better from Week 10.

### Lists

We store assignments in a list of dictionaries because the number of assignments can change. Lists allow us to add and remove assignments using append() and pop(). They also allow us to loop through assignments when filtering courses or calculating progress.

### Tuples and sorting

We use tuples to sort assignments by their deadlines. Each tuple contains a due date and the assignment's original index. This allows us to use the sorting method demonstrated in Week 11 without needing more advanced techniques. Tuples also allow calculate_progress() to return multiple values.

### Text-file storage

We originally considered using JSON but switched to a regular text file because it follows the file-handling methods taught in Week 8. We use open(), write(), close(), split(), and join() to save and rebuild assignment information.

### Deadline management

Dates are stored as strings in YYYY-MM-DD format so they can be compared and sorted chronologically. We use string slicing, conditionals, and lists to validate dates rather than relying on additional date libraries.

### Program structure

Following the Week 12 project example, we separated user interaction from the functions that process information. Input and print statements are kept inside main(), while the other functions receive parameters and return results. This makes the functions easier to understand, reuse, and test independently.

## Team contributions

**Rebecca Brehmer**

- Assignment creation
- Assignment removal
- Assignment display
- Assignment completion tracking
- Testing and documentation of these functions

**Hunter Atkinson**

- Course filtering
- Deadline sorting and date validation
- Upcoming and overdue assignments
- Progress calculations
- File saving and loading
- Main menu
- Testing and documentation of these functions

Both team members contribute to the overall design, integration, documentation, and testing of the program.

## Manual test plan

The following table describes the expected results for typical, boundary, and invalid test cases before automated testing is completed.

| Function | Input or situation | Expected result | Case |
|---|---|---|---|
| add_assignment | Valid assignment information | Assignment added; returns True | Typical |
| add_assignment | Empty assignment list | First assignment added | Boundary |
| add_assignment | Empty assignment name | Returns False; list unchanged | Invalid |
| add_assignment | Priority is "Urgent" | Returns False | Invalid |
| view_assignments | Two assignments | Both assignments included in returned text | Typical |
| view_assignments | Empty list | Returns "No assignments found." | Boundary |
| remove_assignment | Select assignment 2 | Second assignment removed and returned | Typical |
| remove_assignment | Remove the only assignment | List becomes empty | Boundary |
| remove_assignment | Select assignment 99 | Returns None; list unchanged | Invalid |
| mark_completed | Select an incomplete assignment | Completion status becomes True | Typical |
| mark_completed | Select the only assignment | Returns True | Boundary |
| mark_completed | Select assignment 0 | Returns False; list unchanged | Invalid |
| filter_by_course | Course exists | Matching assignments returned | Typical |
| filter_by_course | Course does not exist | Empty list returned | Boundary |
| sort_by_due_date | Assignments with different deadlines | Earliest deadline appears first | Typical |
| sort_by_due_date | Empty list | Empty list returned | Boundary |
| valid_date | 2026-12-08 | Returns True | Typical |
| valid_date | 2028-02-29 | Returns True | Boundary |
| valid_date | 2026-02-30 | Returns False | Invalid |
| get_upcoming | Incomplete assignment due within the date range | Assignment included | Typical |
| get_upcoming | Assignment due today | Assignment included | Boundary |
| get_upcoming | Assignment due on the end date | Assignment included | Boundary |
| get_upcoming | Completed assignment within the date range | Assignment excluded | Typical |
| get_overdue | Incomplete assignment due yesterday | Assignment included | Typical |
| get_overdue | Assignment due today | Assignment excluded | Boundary |
| get_overdue | Completed assignment with a past deadline | Assignment excluded | Typical |
| calculate_progress | Two of four assignments completed | Returns (4, 2, 2, 50.0) | Typical |
| calculate_progress | All assignments completed | Completion percentage is 100% | Boundary |
| calculate_progress | Empty assignment list | Completion percentage is 0% | Boundary |
| save_assignments | List containing assignments | Information saved; returns True | Typical |
| save_assignments | Empty assignment list | Empty file saved; returns True | Boundary |
| load_assignments | Valid saved assignment file | Assignment list rebuilt | Typical |
| load_assignments | File does not exist | Empty list returned | Boundary |
| load_assignments | Incorrect file format | Returns None | Invalid |

## How to run it

Make sure Python 3 is installed and open a terminal in the project folder.

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python3 project.py
```

Choose an option from the menu by entering a number from 1 to 11.

Assignment information is saved when the user selects the save option or exits the program.

## How to run the tests

Once the automated tests are completed, run the following command from the project folder:

```bash
pytest test_project.py
```

Pytest checks the assert statements and reports which tests pass or fail.

## Limitations

- The program does not automatically send deadline reminders.
- The program uses one shared assignment file rather than separate files for different users.
- Dates must be entered in YYYY-MM-DD format.
- Users must manually enter today's date when checking deadlines.
- Users must enter the end date when checking upcoming assignments.
- Assignment names and course names cannot contain the | character because it is used to separate information in the saved file.
- The program uses a text-based menu rather than a graphical interface.

## Sources

- Quan Nguyen — COMP 1110 course lecture notes, Thompson Rivers University, Fall 2026.
- Week 3 — Conditionals and exception handling.
- Week 4 — Functions, parameters, and return values.
- Week 5 — Loops and iteration.
- Week 7 — Strings and Formatting.
- Week 8 — Files, Testing, and Documentation.
- Week 9 — Lists.
- Week 10 — Dictionaries.
- Week 11 — Tuples and Sets.
- Week 12 — Building a Group Project, Step by Step (Pokemon Battle Helper).
- Python for Everybody, Charles R. Severance: https://www.py4e.com/
