
# Assignment Planner

#### Interactive app: coming soon
#### Team: Hunter Atkinson and Rebecca Brehmer — COMP 1110, Fall 2026
#### Repository: https://github.com/rebeccabrehmer/comp1110_assignment_planner

## Description

The Assignment Planner is a Python-based program designed to help university students organize and keep track of their course work. University students often have multiple assignments, quizzes, projects, and exams across different courses. Keeping track of deadlines and prioritizing tasks can become overwhelming, which can lead to missed deadlines and disorganized schedules.

Our program will allow users to add assignments, organize them by course and due date, set priority levels, and track whether tasks have been completed. Users will also be able to view all their assignments, filter assignments by course, identify upcoming and overdue deadlines, and calculate their overall assignment completion progress.

## The files

**project.py** — Contains the main program and the functions used to operate the Assignment Planner. These functions will allow users to add, remove, view, filter, sort, and complete assignments, as well as track deadlines and calculate progress. The program will also include functions for saving and loading assignment information.

**test_project.py** — Contains pytest tests for each of the required functions in project.py. These tests will check that the functions work correctly with different inputs, including invalid and empty inputs.

**requirements.txt** — Lists the external Python libraries required to run the program. The project is planned to use Python's standard library, so no additional installations should be necessary.

**assignments.json** — Stores assignment information so that users can save their assignments and access them again when they reopen the program.

**Rebecca Brehmer** — Assignment creation, assignment removal, completion tracking, and assignment display.

**Hunter Atkinson** — Course filtering, deadline sorting, upcoming and overdue assignment functions, progress calculations, file saving and loading, and the main menu.

## Design choices

Why we chose dictionaries
We chose dictionaries to store individual assignments because each assignment contains several related pieces of information, including its name, course, due date, priority, and completion status. Each piece of information has a descriptive key, making it easier to access and update individual assignment details.

why we chose a list:
We chose to store all assignments in a list of dictionaries because a list allows us to manage multiple assignments together. It also makes it possible to loop through assignments, filter them by course, and sort them by due date.

Why we chose JSON:
We chose JSON for saving assignment information because it allows Python dictionaries and lists to be converted into a format that can be stored in a file. We used Python's built-in json library to save information with json.dump() and load it again with json.load(). This allows assignment information to remain available after the program closes.

What we tried or considered:
we originally were going to use a class but chose dictionaries instead because they are easier to work with and we understand them.

## How to run it

Make sure Python 3 is installed.

Install the required packages:

pip install -r requirements.txt

Run the program:

python3 project.py

## Limitations
The program does not automatically send deadline reminders.

The program currently uses one shared assignment file rather than separate files for different users.

The program expects dates in YYYY-MM-DD format.
## Sources
