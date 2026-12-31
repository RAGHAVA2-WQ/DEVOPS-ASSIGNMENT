# System Architecture

## 1. Architecture style

The project uses a simple modular, layered architecture. The command-line interface receives user input, manager modules apply application rules, and the storage module reads or writes JSON files.

## 2. Component diagram

```text
+------------------------------+
|          User                |
+---------------+--------------+
                |
                v
+------------------------------+
| main.py - Command-line menu  |
+---------------+--------------+
                |
        +-------+--------+
        |                |
        v                v
+---------------+  +------------------+
| Expense       |  | Budget and       |
| Manager       |  | Category Manager |
| expense_      |  | budget_manager.py|
| manager.py    |  +--------+---------+
+-------+-------+           |
        |                   |
        +---------+---------+
                  |
                  v
        +-------------------+
        | storage.py        |
        | JSON read/write   |
        +---------+---------+
                  |
          +-------+-------+
          |               |
          v               v
+----------------+ +----------------+
| expenses.json  | | budgets.json   |
+----------------+ +----------------+
```

## 3. Component responsibilities

| Component | Responsibility |
|---|---|
| `main.py` | Displays menu, accepts input, calls manager functions, and displays results. |
| `expense_manager.py` | Validates and manages expense records. |
| `budget_manager.py` | Manages categories, monthly budgets, and budget calculations. |
| `storage.py` | Provides reusable JSON read and write functions. |
| `data/` | Contains persistent JSON data. |
| `tests/` | Contains automated tests for core behavior. |

## 4. Main application flow

1. The user starts the program with `python main.py`.
2. The menu is displayed.
3. The user selects an operation.
4. The interface collects the required values.
5. The relevant manager validates the values and performs the operation.
6. The storage module saves changes when required.
7. The interface displays the result and returns to the menu.
8. Selecting Exit ends the program.

## 5. Expense creation flow

```text
Start
  |
Choose Add Expense
  |
Read date, category, amount, note
  |
Validate date/category/amount
  |
  +---- Invalid ----> Display error
  |
 Valid
  |
Assign next ID
  |
Save to expenses.json
  |
Display confirmation
  |
Return to menu
```

## 6. Budget report logic

For each configured category, the application totals matching expenses for the selected month.

`Spent = Sum of expense amounts for the category and month`

When a budget exists:

`Remaining = Budget - Spent`

- Positive remaining amount: money remains within the budget.
- Zero: spending exactly matches the budget.
- Negative remaining amount: spending is over budget.

## 7. Data flow and persistence

The storage module resolves the project's root directory and uses the `data/` folder. Expense records and budget settings are stored separately. This keeps application logic independent from the JSON file operations.

## 8. Design benefits

- Modules have focused responsibilities.
- Storage code is reusable.
- The application can be tested without using the interactive menu.
- JSON files are easy to inspect for a beginner project.
- New interfaces or storage methods could be added later without putting all logic into `main.py`.

## 9. Current architecture limitations

The current design is intended for a small local single-user application. It does not provide concurrent-write protection, database transactions, authentication, encrypted storage, or remote synchronization.
