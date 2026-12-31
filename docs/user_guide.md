# User Guide

## 1. Start the application

Open a terminal in the project root folder and run:

```bash
python main.py
```

If your computer uses the `python3` command, run `python3 main.py`.

## 2. Main menu

| Option | Function |
|---|---|
| 1 | Add expense |
| 2 | View all expenses |
| 3 | View expenses by month |
| 4 | Delete expense |
| 5 | Add category |
| 6 | View categories |
| 7 | Set monthly category budget |
| 8 | Monthly budget report |
| 0 | Exit |

## 3. Add an expense

1. Select option 1.
2. Enter a date in `YYYY-MM-DD` format, for example `2026-12-31`.
3. Enter a category, for example `Food`.
4. Enter an amount greater than zero.
5. Enter a note, or leave it blank.
6. The application saves the expense and displays its ID.

## 4. View expenses

Select option 2 to display all saved expenses. The table contains the ID, date, category, amount, and note.

## 5. Filter by month

Select option 3 and enter a month such as `2026-12`. Only expenses whose date belongs to that month are displayed.

## 6. Delete an expense

Select option 4 and enter the ID shown in the expense list. The application removes that record if the ID exists.

## 7. Add a category

Select option 5 and enter a category name, such as `Medical`. Blank and duplicate category names are rejected.

## 8. Set a monthly budget

1. Add the category first if it does not already exist.
2. Select option 7.
3. Enter the category name.
4. Enter the month in `YYYY-MM` format.
5. Enter a positive budget amount.

## 9. View a budget report

Select option 8 and enter the month. The report shows each category's spending, configured budget, and remaining amount or overspending status.

## 10. Where is the data saved?

- Expense entries: `data/expenses.json`
- Categories and budgets: `data/budgets.json`

Do not manually edit these files while the program is running. Keep a backup before making manual changes.

## 11. Input rules and troubleshooting

| Problem | What to do |
|---|---|
| Python command not found | Install Python 3 and try `python3 main.py`. |
| Invalid date | Use `YYYY-MM-DD`, such as `2026-12-31`. |
| Invalid month | Use `YYYY-MM`, such as `2026-12`. |
| Amount rejected | Enter a numeric value greater than zero. |
| Category not found for budget | Add the category before setting its budget. |
| Data file cannot be saved | Check that the project folder and `data/` directory are writable. |

The app is a local record-keeping utility. It does not connect to a bank or make payments.
