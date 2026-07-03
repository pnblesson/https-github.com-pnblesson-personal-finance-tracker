"""
main.py
-------
The entry point. Run this file: `python3 main.py`

This is a command-line menu app — no web framework needed, which makes
it a good fit for practicing core Python (functions, loops, conditionals,
classes, exception handling) without extra complexity.
"""

from database import Database
from visualizer import Visualizer


def print_menu():
    print("\n===== PERSONAL FINANCE TRACKER =====")
    print("1. Add an expense")
    print("2. View all expenses")
    print("3. View spending by category")
    print("4. View monthly trend")
    print("5. Generate charts (saves PNG files)")
    print("6. Delete an expense")
    print("7. Exit")


def add_expense_flow(db):
    category = input("Category (e.g., Food, Rent, Travel): ").strip()
    description = input("Description (optional): ").strip()

    while True:
        try:
            amount = float(input("Amount: "))
            break
        except ValueError:
            print("Please enter a valid number.")

    date_input = input("Date (YYYY-MM-DD) [press Enter for today]: ").strip()
    expense_date = date_input if date_input else None

    expense_id = db.add_expense(category, amount, description, expense_date)
    print(f"Added expense #{expense_id}.")


def view_all_expenses(db):
    rows = db.get_all_expenses()
    if not rows:
        print("No expenses recorded yet.")
        return

    print(f"\n{'ID':<4}{'Date':<12}{'Category':<15}{'Description':<20}{'Amount':>10}")
    print("-" * 61)
    for row in rows:
        exp_id, exp_date, category, description, amount = row
        print(f"{exp_id:<4}{exp_date:<12}{category:<15}{(description or ''):<20}{amount:>10.2f}")


def view_by_category(db):
    rows = db.get_expenses_by_category()
    if not rows:
        print("No expenses recorded yet.")
        return

    print(f"\n{'Category':<15}{'Total':>10}")
    print("-" * 25)
    for category, total in rows:
        print(f"{category:<15}{total:>10.2f}")


def view_monthly_trend(db):
    rows = db.get_monthly_totals()
    if not rows:
        print("No expenses recorded yet.")
        return

    print(f"\n{'Month':<10}{'Total':>10}")
    print("-" * 20)
    for month, total in rows:
        print(f"{month:<10}{total:>10.2f}")


def generate_charts(db, viz):
    category_data = db.get_expenses_by_category()
    monthly_data = db.get_monthly_totals()

    path1 = viz.plot_category_breakdown(category_data)
    path2 = viz.plot_monthly_trend(monthly_data)

    if path1:
        print(f"Saved category chart to: {path1}")
    if path2:
        print(f"Saved monthly trend chart to: {path2}")


def delete_expense_flow(db):
    view_all_expenses(db)
    try:
        expense_id = int(input("\nEnter the ID of the expense to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    if db.delete_expense(expense_id):
        print(f"Deleted expense #{expense_id}.")
    else:
        print(f"No expense found with ID {expense_id}.")


def main():
    db = Database()
    viz = Visualizer()

    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_expense_flow(db)
        elif choice == "2":
            view_all_expenses(db)
        elif choice == "3":
            view_by_category(db)
        elif choice == "4":
            view_monthly_trend(db)
        elif choice == "5":
            generate_charts(db, viz)
        elif choice == "6":
            delete_expense_flow(db)
        elif choice == "7":
            print("Goodbye!")
            db.close()
            break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()
