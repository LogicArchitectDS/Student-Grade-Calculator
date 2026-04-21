# Student Grade Calculator

## Description
A Python command-line application that evaluates student marks and assigns a corresponding letter grade along with tailored, encouraging feedback. The program is built with robust error handling to manage invalid user inputs without crashing.

## Technical Requirements Implemented
* **Control Flow:** Utilizes an `if-elif-else` ladder to determine grade brackets efficiently.
* **Input Validation:** Enforces a strict `0-100` acceptable range for scores.
* **Modularity:** Logic is separated into distinct functions (`determine_grade` and `get_valid_input`).
* **Error Handling:** Implements a `while` loop with a `try-except` block to continuously prompt the user until a valid numerical input is provided, preventing `ValueError` crashes.

## How to Run
1. Ensure Python 3.x is installed on your system.
2. Open a terminal or command prompt.
3. Navigate to the directory containing the file.
4. Execute the script: `python grade_calculator.py`
5. Follow the on-screen prompts to input scores.