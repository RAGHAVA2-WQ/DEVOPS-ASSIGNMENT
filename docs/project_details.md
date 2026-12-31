# Project Details — Personal Expense Tracker

## 1. Introduction

Personal Expense Tracker is a Python command-line application that records daily expenses and helps a user compare spending with monthly category budgets. It is intended as a small, understandable software project for an individual student.

## 2. Problem statement

People make frequent small purchases and may not keep a clear record of where their money goes. Without a simple record and spending limit, it can be difficult to review monthly expenses or identify a category that has exceeded its planned budget.

## 3. Proposed solution

The application provides a menu-driven interface to:
- Record an expense with a date, category, amount, and optional note.
- View all recorded expenses or filter them by month.
- Remove an expense using its ID.
- Maintain spending categories.
- Set a monthly budget for a category.
- Review category-wise spending and remaining budget.

The information is stored locally in JSON files.

## 4. Objectives

1. Make expense entry simple through a text-based menu.
2. Validate dates, categories, and positive amounts.
3. Organize expenses under named categories.
4. Calculate monthly spending for each category.
5. Compare spending with the configured budget.
6. Demonstrate modular Python development, unit testing, and Git-based version control.

## 5. Scope

### Included in the current version
- Single-user local expense tracking.
- Add, list, month-filter, and delete operations.
- Add and list categories.
- Set monthly category budgets.
- Category-wise budget report.
- JSON-based local persistence.
- Automated unit tests.

### Not included in the current version
- User accounts, authentication, or cloud synchronization.
- Bank account or payment gateway integration.
- Receipt image scanning or OCR.
- Automatic financial recommendations.
- GUI, mobile app, or hosted web service.
- Encryption of local JSON data.

## 6. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The user can add an expense. |
| FR-02 | The application validates the date and amount. |
| FR-03 | The user can view all expenses. |
| FR-04 | The user can filter expenses by month. |
| FR-05 | The user can delete an expense by ID. |
| FR-06 | The user can add and view categories. |
| FR-07 | The user can set a monthly category budget. |
| FR-08 | The application calculates monthly category spending. |
| FR-09 | The report shows remaining budget or overspending. |
| FR-10 | Expense and budget data persist in JSON files. |

## 7. Non-functional requirements

- **Usability:** menu options and prompts should be clear.
- **Maintainability:** expense, budget, and storage logic are separated into modules.
- **Portability:** the project uses Python standard-library modules.
- **Reliability:** invalid dates and non-positive amounts are rejected by the expense manager.
- **Testability:** core operations have automated unit tests.
- **Privacy:** records remain in local files unless the user chooses to share the repository or files.

## 8. Modules

### 8.1 User interface — `main.py`
Displays the menu, reads user input, calls the relevant manager functions, and prints results.

### 8.2 Expense management — `src/expense_manager.py`
Adds, lists, filters, validates, and deletes expense records.

### 8.3 Budget and category management — `src/budget_manager.py`
Maintains categories, saves monthly category limits, and calculates the monthly report.

### 8.4 Storage — `src/storage.py`
Reads and writes JSON data under the project's `data/` directory.

### 8.5 Tests — `tests/test_expense_tracker.py`
Checks important expense and budget behaviors using Python's `unittest` framework.

## 9. Data design

### Expense entity

| Field | Description |
|---|---|
| id | Unique string identifier assigned by the application |
| date | Expense date in YYYY-MM-DD format |
| category | Category name |
| amount | Positive numeric amount |
| note | Optional description |

### Budget data
- `categories`: list of available category names.
- `budgets`: dictionary of budget amounts keyed by `YYYY-MM|Category`.

### File mapping
- `data/expenses.json` stores the expense list.
- `data/budgets.json` stores categories and monthly budgets.

## 10. Technology requirements

- Python 3.9 or later recommended.
- JSON for local data.
- Python standard library: `json`, `pathlib`, `datetime`, and `unittest`.
- Git and GitHub for source control and remote hosting.

No third-party Python package is currently required.

## 11. Expected output

The CLI presents a numbered menu. After an operation, it prints a confirmation, a list of matching expenses, or a monthly category budget report. Invalid inputs produce an error message and return the user to the menu.

## 12. Constraints and assumptions

- One person uses the local application at a time.
- The user enters dates and amounts manually.
- The user creates a category before assigning a budget to it.
- The JSON files must remain writable by the application.
- This is an educational expense-recording tool, not a banking or accounting system.

## 13. Future scope

Potential improvements include editing expenses, CSV export, category search, recurring expense reminders, charts, a graphical interface, and optional database storage. These are planned ideas, not current features.
