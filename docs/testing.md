# Testing Guide

## 1. Purpose

Automated tests help confirm that important expense and budget operations behave as expected. The project uses Python's built-in `unittest` module, so no testing package needs to be installed.

## 2. Run the test suite

From the project root:

```bash
python -m unittest discover -s tests -v
```

## 3. Current test cases

| Test | Expected behavior |
|---|---|
| Add and list expense | A valid expense is saved and can be retrieved. |
| Reject invalid date | A date outside the required format raises a validation error. |
| Filter by month | Only expenses for the requested month are returned. |
| Delete expense | The selected expense is removed. |
| Budget report | Category spending and remaining budget are calculated correctly. |

## 4. Test isolation

The tests create a temporary directory and redirect the storage module to that directory. This prevents the test cases from modifying the user's normal JSON data files.

## 5. Manual smoke test

After the automated tests, run the application:

```bash
python main.py
```

Try adding an expense, listing it, filtering its month, setting a category budget, viewing the report, and deleting the expense.

## 6. Interpreting results

A successful test run displays each test name followed by `ok`, then a summary showing the number of tests run and `OK`.

If a test fails:
1. Read the failing test name and traceback.
2. Identify the relevant module.
3. Fix the implementation or test expectation.
4. Run the full test command again.

## 7. Future test coverage

Additional tests can be written for duplicate categories, blank category names, zero or negative budgets, invalid month values, unknown expense IDs, and corrupted JSON files. These are suggested coverage improvements and are not all represented in the current test suite.
