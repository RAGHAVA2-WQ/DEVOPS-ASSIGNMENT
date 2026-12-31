# Personal Expense Tracker

A Python command-line application for recording personal expenses, organizing spending categories, and monitoring monthly budgets. It is designed as a beginner-friendly individual DevOps project using only the Python standard library.

## Contents

- [Project overview](#project-overview)
- [Current features](#current-features)
- [Technology stack](#technology-stack)
- [Project structure](#project-structure)
- [Installation and execution](#installation-and-execution)
- [How to use](#how-to-use)
- [Data storage](#data-storage)
- [Testing](#testing)
- [Documentation](#documentation)
- [Limitations and future enhancements](#limitations-and-future-enhancements)

## Project overview

**Problem:** It can be difficult to remember small daily purchases and notice when spending in a category exceeds a monthly limit.

**Solution:** This application stores expense entries locally in JSON files and calculates monthly category spending against budgets.

**Application type:** Command-line interface (CLI)  
**Primary language:** Python 3  
**Storage:** Local JSON files  
**External packages:** None required

## Current features

### Expense management
- Add an expense with date, category, amount, and optional note.
- Validate the date using the `YYYY-MM-DD` format.
- Reject empty categories and non-positive amounts.
- Assign an ID to each new expense.
- Display all saved expenses.
- Filter expenses by month using `YYYY-MM`.
- Delete an expense by its ID.

### Category management
- Start with Food, Travel, Education, Bills, Shopping, and Other.
- Add a new category.
- Prevent blank and duplicate category names.
- Display the available categories.

### Monthly budget management
- Set a monthly budget for an existing category.
- Calculate category-wise monthly spending.
- Show the budget and remaining amount.
- Identify when spending is above the planned budget.
- Display a message when a category has no budget configured.

### Local data persistence
- Save expense records in `data/expenses.json`.
- Save categories and budget limits in `data/budgets.json`.
- Keep data available between application runs on the same machine.

## Technology stack

| Technology | Purpose |
|---|---|
| Python 3 | Application logic and CLI |
| JSON | Local data persistence |
| pathlib | File and directory paths |
| unittest | Automated unit testing |
| Git | Version control |
| GitHub | Remote repository and collaboration workflow |

## Project structure

```text
DEVOPS-ASSIGNMENT/
├── main.py
├── README.md
├── TASKS.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── storage.py
│   ├── expense_manager.py
│   └── budget_manager.py
├── data/
│   ├── expenses.json
│   └── budgets.json
├── tests/
│   └── test_expense_tracker.py
└── docs/
    ├── project_details.md
    ├── architecture.md
    ├── user_guide.md
    ├── testing.md
    ├── roadmap.md
    └── git_workflow.md
```

## Web deployment (Streamlit)\n\nThe repository includes `app.py` for a browser-based interface. To publish it, sign in to [Streamlit Community Cloud](https://share.streamlit.io/) with GitHub, choose **Create app**, select repository `RAGHAVA2-WQ/DEVOPS-ASSIGNMENT`, branch `main`, and main file path `app.py`, then click **Deploy**. Streamlit will provide the live `streamlit.app` URL after the build succeeds.\n\n## Installation and execution

### Requirements
- Python 3.9 or later recommended.
- Git (optional, for version-control operations).

### Clone the repository
```bash
git clone https://github.com/RAGHAVA2-WQ/DEVOPS-ASSIGNMENT.git
cd DEVOPS-ASSIGNMENT
```

### Run the application
```bash
python main.py
```

On some systems, use `python3 main.py`.

No `pip install` step is required because the application uses Python's standard library only. The `requirements.txt` file is retained to make the dependency status explicit.

## How to use

When the program starts, it displays a menu:

| Option | Action |
|---|---|
| 1 | Add expense |
| 2 | View all expenses |
| 3 | View expenses by month |
| 4 | Delete expense |
| 5 | Add category |
| 6 | View categories |
| 7 | Set monthly category budget |
| 8 | View monthly budget report |
| 0 | Exit |

Enter the option number and follow the prompts. Dates must use `YYYY-MM-DD`; months must use `YYYY-MM`; amounts must be greater than zero. Add a category before setting a budget for it.

## Data storage

The application creates or updates its JSON data files in the `data/` directory.

Example expense record:

```json
{
  "id": "1",
  "date": "2026-12-31",
  "category": "Food",
  "amount": 120.0,
  "note": "Lunch"
}
```

Budget entries are stored by month and category, for example `2026-12|Food`. These files are plain local files; do not store bank credentials or other secrets in them.

## Testing

Run the automated tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

The current test suite covers adding and listing an expense, invalid date rejection, month filtering, deleting an expense, and budget report calculations.

## Documentation

- [Project details](docs/project_details.md) — problem, goals, modules, scope, and data design.
- [Architecture](docs/architecture.md) — component responsibilities and application flow.
- [User guide](docs/user_guide.md) — menu instructions and input rules.
- [Testing guide](docs/testing.md) — test execution and current coverage.
- [Roadmap](docs/roadmap.md) — planned improvements, separate from implemented features.
- [Git workflow](docs/git_workflow.md) — branches, commits, pull requests, and conflict practice.

## Limitations and future enhancements

The current version is a local single-user CLI application. It does not connect to bank accounts, process payments, provide financial advice, encrypt local files, or provide a graphical/web interface.

Possible future enhancements are listed in [the roadmap](docs/roadmap.md). They are proposals and should not be considered implemented until code and tests are added.
