from datetime import date
from .storage import read_json, write_json

FILE_NAME = "expenses.json"


def _valid_date(value):
    try:
        date.fromisoformat(value)
        return True
    except (TypeError, ValueError):
        return False


def list_expenses():
    return read_json(FILE_NAME, [])


def add_expense(expense_date, category, amount, note=""):
    if not _valid_date(expense_date):
        raise ValueError("Date must use YYYY-MM-DD format.")
    if not category.strip():
        raise ValueError("Category cannot be empty.")
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    expenses = list_expenses()
    next_id = max((int(item["id"]) for item in expenses), default=0) + 1
    item = {
        "id": str(next_id),
        "date": expense_date,
        "category": category.strip().title(),
        "amount": round(float(amount), 2),
        "note": note.strip()
    }
    expenses.append(item)
    write_json(FILE_NAME, expenses)
    return item


def expenses_for_month(month):
    if len(month) != 7 or month[4] != "-" or not _valid_date(month + "-01"):
        raise ValueError("Month must use YYYY-MM format.")
    return [item for item in list_expenses() if item["date"].startswith(month)]


def delete_expense(expense_id):
    expenses = list_expenses()
    remaining = [item for item in expenses if item["id"] != str(expense_id)]
    if len(remaining) == len(expenses):
        return False
    write_json(FILE_NAME, remaining)
    return True
