# Product Roadmap

This document separates features available today from ideas that may be developed later. Roadmap items are not implemented features.

## Current release — CLI and JSON storage

- [x] Add expense records.
- [x] List all expenses.
- [x] Filter expenses by month.
- [x] Delete an expense by ID.
- [x] Add and list categories.
- [x] Set monthly category budgets.
- [x] View category-wise spending and budget status.
- [x] Store records in JSON files.
- [x] Include unit tests and project documentation.

## Planned improvements

### Expense management
- [ ] Edit an existing expense.
- [ ] Search expenses by category or note.
- [ ] Sort expenses by date or amount.
- [ ] Add recurring expense templates.

### Reports and export
- [ ] Export expenses to CSV.
- [ ] Show weekly and yearly summaries.
- [ ] Add category-wise charts.
- [ ] Compare spending across months.

### User experience
- [ ] Add a graphical user interface.
- [ ] Add clearer confirmation prompts before deletion.
- [ ] Improve input validation and error messages.

### Engineering and DevOps
- [ ] Add continuous integration to run tests on each push.
- [ ] Add code quality checks.
- [ ] Add test coverage reporting.
- [ ] Package the application for easier installation.
- [ ] Add a database option for larger datasets.

## Suggested development order

1. Add tests for validation edge cases.
2. Implement edit and search features.
3. Add CSV export and summary reports.
4. Add continuous integration for automated test execution.
5. Consider a GUI or database only after the CLI workflow is stable.

## Scope and safety notes

The project should remain a local educational expense tracker unless its scope is deliberately expanded. Bank integrations, handling sensitive financial credentials, cloud synchronization, and financial recommendations require separate security, privacy, and product design work.
