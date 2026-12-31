# Project Details — Personal Expense Tracker

## Objective
To build a small command-line application that helps a user record personal expenses and compare monthly category spending with planned budgets.

## Problem statement
People may lose track of small daily purchases and exceed their monthly spending limits. This application keeps expense records in local JSON files and provides a simple category-wise budget report.

## Modules
1. **Expense Management:** validates, adds, lists, filters and deletes expense records.
2. **Category and Budget Management:** maintains spending categories, stores monthly limits and calculates category-wise spending and remaining balance.

## Technologies
- Python 3
- JSON file storage
- Python `unittest`
- Git and GitHub

## Data design
An expense contains `id`, `date`, `category`, `amount` and `note`.
Budget data contains a list of categories and a dictionary keyed by `YYYY-MM|Category`.

## Limitations
This is an educational local application. It does not connect to a bank, process payments, provide financial advice, or encrypt local data.
