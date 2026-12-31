from .storage import read_json, write_json
from .expense_manager import expenses_for_month

CATEGORY_FILE = "budgets.json"
DEFAULT_CATEGORIES = ["Food", "Travel", "Education", "Bills", "Shopping", "Other"]


def _load():
    return read_json(CATEGORY_FILE, {"categories": DEFAULT_CATEGORIES, "budgets": {}})


def add_category(name):
    if not name or not name.strip():
        raise ValueError("Category name cannot be empty.")
    data = _load()
    category = name.strip().title()
    if category.lower() in [item.lower() for item in data["categories"]]:
        raise ValueError("Category already exists.")
    data["categories"].append(category)
    write_json(CATEGORY_FILE, data)
    return category


def list_categories():
    return _load()["categories"]


def set_budget(category, month, amount):
    if not category or category.strip().lower() not in [x.lower() for x in list_categories()]:
        raise ValueError("Add the category before setting its budget.")
    if len(month) != 7 or month[4] != "-":
        raise ValueError("Month must use YYYY-MM format.")
    try:
        from datetime import date
        date.fromisoformat(month + "-01")
    except ValueError:
        raise ValueError("Month must be a valid YYYY-MM value.")
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("Budget must be greater than zero.")

    data = _load()
    key = f"{month}|{category.strip().title()}"
    data["budgets"][key] = round(float(amount), 2)
    write_json(CATEGORY_FILE, data)


def budget_report(month):
    expenses = expenses_for_month(month)
    data = _load()
    report = []
    for category in data["categories"]:
        spent = sum(x["amount"] for x in expenses if x["category"].lower() == category.lower())
        budget = data["budgets"].get(f"{month}|{category}")
        report.append({
            "category": category,
            "spent": round(spent, 2),
            "budget": budget,
            "remaining": round(budget - spent, 2) if budget is not None else None
        })
    return report


def show_budget_report(month):
    print(f"\nBudget report for {month}")
    print("Category | Spent | Budget | Remaining / Status")
    print("-" * 58)
    for row in budget_report(month):
        if row["budget"] is None:
            status = "No budget set"
            budget_text = "-"
        else:
            budget_text = f"₹{row['budget']:.2f}"
            status = f"₹{row['remaining']:.2f} left" if row["remaining"] >= 0 else f"₹{-row['remaining']:.2f} over budget"
        print(f"{row['category']} | ₹{row['spent']:.2f} | {budget_text} | {status}")
