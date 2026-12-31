# Python Attendance Checker

**Author:** [Your Name]

## Description
A simple Python program that asks for a student's name, course, total number of classes, and number of classes attended. It calculates the attendance percentage and checks whether the student is allowed to sit for the exam.

## Attendance Rule
- Attendance of 75% or above: Allowed for exam
- Attendance below 75%: Not allowed for exam

## How to Run
1. Make sure Python 3 is installed.
2. Open a terminal in this project folder.
3. Run:

```bash
python attendance_checker.py
```

## Input Validation
The program checks that:
- The total number of classes is a positive whole number.
- The number of classes attended is between 0 and the total number of classes.

## Example
If 20 classes were held and the student attended 15:

Attendance percentage = (15 / 20) * 100 = 75%

Result: Allowed for exam
