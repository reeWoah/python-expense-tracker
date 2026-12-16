
# Personal Expense Tracker

## Project Overview

The Personal Expense Tracker is a Python-based command-line
application designed to help users record, manage and monitor
their personal expenses.

The application addresses the challenge of tracking daily
spending by providing users with a simple and organised way
to manage expenses, calculate total spending and retrieve
previously saved financial records.

## Features

- Add expenses by category.
- View recorded expenses.
- Calculate total spending in South African Rand (ZAR).
- Save expenses to a JSON file.
- Retrieve previously saved expenses.
- Validate user inputs and handle invalid entries.
- Prevent negative and non-finite expense amounts.
- Accumulate expenses within existing categories.
- Protect saved data through safe file replacement.
- Notify users of unsaved changes before exiting.

## Technologies and Tools

- Python 3
- JSON
- Visual Studio Code
- Linux (WSL Ubuntu)

## Technical Skills Applied

- Python programming
- Modular programming and functions
- Dictionaries and data structures
- Loops and conditional statements
- Exception handling
- Input and data validation
- File handling and data persistence
- Data integrity
- Software testing and debugging

## Installation and Usage

### Prerequisites

- Python 3 installed on your computer.
- A terminal or command prompt.

### Running the Application

1. Download or clone this repository.
2. Open a terminal in the project directory.
3. Run the following command:

       python3 expense_trackers.py

   On Windows, you can also use:

       python expense_trackers.py

4. Follow the interactive menu to manage your expenses.

No third-party Python packages are required.

## Application Menu

    ===== PERSONAL EXPENSE TRACKER =====
    1. Add expense
    2. View expenses
    3. Calculate total expenses
    4. Save expenses
    5. Exit

## Data Storage

Expenses are stored locally in an expenses.json file.
The application creates this file when expenses are saved.

Previously saved records are loaded when the application
is restarted.

Personal expense data is excluded from version control.

## Testing

The application was manually tested throughout development
to verify functionality, reliability and data integrity.

Testing included:

- Functional testing
- Edge-case testing
- Regression testing
- Input validation testing
- Error handling testing
- Data persistence testing

Test scenarios included:

- Adding valid expenses.
- Entering invalid and negative amounts.
- Entering empty categories.
- Adding expenses to existing categories.
- Handling missing or corrupted JSON files.
- Handling non-finite values and numerical overflow.
- Saving and retrieving expense records.
- Exiting with unsaved changes.

All eight final release checks passed successfully.

## Current Limitations

- Command-line interface only.
- Expenses are aggregated by category.
- No individual transaction history or date tracking.
- Local JSON storage rather than a database.
- No graphical financial reports.
- No automated test suite.

## Future Improvements

- Develop a graphical user interface.
- Introduce individual transaction records and dates.
- Integrate an SQLite database.
- Add monthly budgets and spending alerts.
- Introduce spending charts and financial reports.
- Improve monetary precision using Decimal.
- Implement automated unit tests.

## Project Objectives

This project was developed to strengthen practical Python
programming skills and gain experience in building,
testing, documenting and maintaining a functional
software application.
