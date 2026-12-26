# EduTrack — Student Management System

A menu-driven Student Management System built with Python. EduTrack helps manage student records, subject marks, results, and a class leaderboard through a simple terminal interface.

## Features

- Add student records with roll numbers, names, and subject-wise marks
- View all saved student records
- Calculate totals, percentages, and pass/fail results
- Display the top three students on a class leaderboard
- Search for a student by roll number
- Update a student's name or subject marks
- Delete a student record with confirmation
- Input validation for roll numbers, names, subject names, and marks

## Requirements

- Python 3.8 or later

No third-party packages are required.

## Run the project

1. Clone this repository:

   ```bash
   git clone https://github.com/TarunIsOkay/Python-EduTrack-Student-Management-System.git
   ```

2. Open the project folder:

   ```bash
   cd Python-EduTrack-Student-Management-System
   ```

3. Run the program (once `main.py` has been added):

   ```bash
   python main.py
   ```

   On some Windows installations, use `py main.py` instead.

## How it works

EduTrack uses a terminal menu to let the user choose an operation. Student records are held in a Python dictionary while the program is running. The current version is an in-memory project: **records are not saved after the program closes**.

## Concepts practiced

- Variables and data types
- Dictionaries, lists, and tuples
- Conditional statements and loops
- Functions and modular program structure
- Input validation
- Sorting and basic result calculations

## Planned improvements

- Save and load records using JSON or CSV
- Add database support
- Export student result reports
- Add automated tests

## Author

**TarunIsOkay**

---

This project was created as a Python learning project to practice building a practical, function-based command-line application.
