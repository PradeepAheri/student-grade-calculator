# Student Grade Calculator

A beginner-friendly command-line application that calculates a student's average, letter grade, and pass/fail status from a list of scores. It is designed as a small academic project demonstrating Python functions, input validation, data classes, and automated tests.

## Technologies

- Python 3.10 or later
- Python standard library (`dataclasses` and `unittest`)

No third-party packages are required.

## Features

- Accepts any number of comma-separated scores from 0 to 100.
- Calculates and displays the average to two decimal places.
- Assigns grades using these boundaries: A (90-100), B (80-89.99), C (70-79.99), D (60-69.99), and F (below 60).
- Reports Pass for an average of 60 or higher, and Fail otherwise.
- Validates blank input, non-numeric scores, and scores outside the allowed range.
- Includes unit tests for the calculations, grade boundaries, and invalid input.

## Run the application

Install Python 3.10 or later, then open a terminal in the project folder.

On Windows:

```powershell
py -3 grade_calculator.py
```

On macOS or Linux:

```sh
python3 grade_calculator.py
```

Enter the student's name, then enter scores separated by commas. For example:

```text
Student name: Alex
Scores (comma-separated, 0-100): 78, 85, 92

Student: Alex
Average: 85.00
Letter grade: B
Status: Pass
```

## Run the tests

On Windows:

```powershell
py -3 -m unittest discover -s tests -v
```

On macOS or Linux:

```sh
python3 -m unittest discover -s tests -v
```
