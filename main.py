from src.expense_manager import add_expense, list_expenses, expenses_for_month, delete_expense
from src.budget_manager import add_category, list_categories, set_budget, show_budget_report


def read_amount():
    while True:
        try:
            amount = float(input("Amount (₹): "))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number.")


def main():
    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View expenses by month")
        print("4. Delete expense")
        print("5. Add category")
        print("6. View categories")
        print("7. Set monthly category budget")
        print("8. Monthly budget report")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category: ").strip()
            amount = read_amount()
            note = input("Note (optional): ").strip()
            try:
                item = add_expense(date, category, amount, note)
                print(f"Expense saved with ID {item['id']}.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "2":
            show_expenses(list_expenses())
        elif choice == "3":
            month = input("Month (YYYY-MM): ").strip()
            try:
                show_expenses(expenses_for_month(month))
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "4":
            expense_id = input("Expense ID to delete: ").strip()
            print("Deleted." if delete_expense(expense_id) else "Expense ID not found.")
        elif choice == "5":
            name = input("New category name: ").strip()
            try:
                add_category(name)
                print("Category saved.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "6":
            print("Categories:", ", ".join(list_categories()) or "No categories yet")
        elif choice == "7":
            category = input("Category: ").strip()
            month = input("Month (YYYY-MM): ").strip()
            amount = read_amount()
            try:
                set_budget(category, month, amount)
                print("Budget saved.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "8":
            month = input("Month (YYYY-MM): ").strip()
            try:
                show_budget_report(month)
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "0":
            print("Thank you for using Personal Expense Tracker.")
            break
        else:
            print("Invalid option. Choose 0–8.")


def show_expenses(items):
    if not items:
        print("No expenses found.")
        return
    print("\nID | Date | Category | Amount | Note")
    print("-" * 65)
    for item in items:
        print(f"{item['id']} | {item['date']} | {item['category']} | ₹{item['amount']:.2f} | {item['note']}")


if __name__ == "__main__":
    main()
