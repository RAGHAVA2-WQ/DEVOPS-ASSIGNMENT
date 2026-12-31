import streamlit as st
from datetime import date
from src.expense_manager import add_expense, list_expenses, expenses_for_month, delete_expense
from src.budget_manager import add_category, list_categories, set_budget, budget_report

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💰", layout="wide")
st.title("💰 Personal Expense Tracker")
st.caption("Record expenses, organize categories, and monitor monthly budgets.")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Choose a page", ["Dashboard", "Add expense", "Expenses", "Categories", "Monthly budget"])

if page == "Dashboard":
    expenses = list_expenses()
    today_month = date.today().strftime("%Y-%m")
    month_items = expenses_for_month(today_month)
    total = sum(item["amount"] for item in month_items)
    a, b, c = st.columns(3)
    a.metric("Total expenses", f"₹{sum(x['amount'] for x in expenses):,.2f}")
    b.metric("This month", f"₹{total:,.2f}")
    c.metric("Number of expenses", len(expenses))
    st.subheader(f"Recent expenses — {today_month}")
    if month_items:
        st.dataframe(month_items[::-1][:10], use_container_width=True, hide_index=True)
    else:
        st.info("No expenses recorded for this month yet.")

elif page == "Add expense":
    st.subheader("Add a new expense")
    categories = list_categories()
    with st.form("add_expense_form"):
        expense_date = st.date_input("Date", value=date.today())
        category = st.selectbox("Category", categories)
        amount = st.number_input("Amount (₹)", min_value=0.01, step=1.0, format="%.2f")
        note = st.text_input("Note (optional)")
        submitted = st.form_submit_button("Save expense", type="primary")
    if submitted:
        try:
            item = add_expense(expense_date.isoformat(), category, amount, note)
            st.success(f"Expense saved. ID: {item['id']}")
        except ValueError as exc:
            st.error(str(exc))

elif page == "Expenses":
    st.subheader("Your expenses")
    month_filter = st.text_input("Filter by month (YYYY-MM)", value=date.today().strftime("%Y-%m"))
    try:
        items = expenses_for_month(month_filter) if month_filter else list_expenses()
        if items:
            st.dataframe(items, use_container_width=True, hide_index=True)
            ids = [x["id"] for x in items]
            selected = st.selectbox("Select an expense ID to delete", ids)
            if st.button("Delete selected expense"):
                if delete_expense(selected):
                    st.success("Expense deleted. Refresh the page to update the table.")
                    st.rerun()
        else:
            st.info("No expenses found.")
    except ValueError as exc:
        st.error(str(exc))

elif page == "Categories":
    st.subheader("Manage categories")
    st.write(", ".join(list_categories()))
    with st.form("category_form"):
        name = st.text_input("New category name")
        submitted = st.form_submit_button("Add category")
    if submitted:
        try:
            add_category(name)
            st.success(f"Category '{name.strip().title()}' added.")
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))

elif page == "Monthly budget":
    st.subheader("Set a monthly category budget")
    categories = list_categories()
    with st.form("budget_form"):
        category = st.selectbox("Category", categories)
        month = st.text_input("Month (YYYY-MM)", value=date.today().strftime("%Y-%m"))
        amount = st.number_input("Budget (₹)", min_value=0.01, step=100.0, format="%.2f")
        submitted = st.form_submit_button("Save budget")
    if submitted:
        try:
            set_budget(category, month, amount)
            st.success("Monthly budget saved.")
        except ValueError as exc:
            st.error(str(exc))
    report_month = st.text_input("Report month (YYYY-MM)", value=date.today().strftime("%Y-%m"), key="report_month")
    try:
        report = budget_report(report_month)
        st.subheader(f"Budget report — {report_month}")
        st.dataframe(report, use_container_width=True, hide_index=True)
        over = [r for r in report if r["remaining"] is not None and r["remaining"] < 0]
        if over:
            st.warning("Some categories are over budget: " + ", ".join(r["category"] for r in over))
    except ValueError as exc:
        st.error(str(exc))

st.divider()
st.caption("Personal Expense Tracker • Python + Streamlit • Data is stored in local JSON files.")
