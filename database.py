"""
database.py
-----------
Handles all interaction with the SQLite database.

Why a class here?
Wrapping the database logic in a class (instead of loose functions) means
we can hold one open connection, reuse it across methods, and keep all
SQL in one place. This is a small taste of OOP applied to a real problem.
"""

import sqlite3
from datetime import date


class Database:
    def __init__(self, db_path="finance.db"):
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()
        self._create_table()

    def _create_table(self):
        """Create the expenses table if it doesn't already exist."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                amount REAL NOT NULL
            )
        """)
        self.connection.commit()

    def add_expense(self, category, amount, description="", expense_date=None):
        """Insert one expense record. Defaults to today's date."""
        if expense_date is None:
            expense_date = str(date.today())

        self.cursor.execute(
            "INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
            (expense_date, category, description, amount)
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def get_all_expenses(self):
        """Return every expense as a list of tuples."""
        self.cursor.execute("SELECT id, date, category, description, amount FROM expenses ORDER BY date DESC")
        return self.cursor.fetchall()

    def get_expenses_by_category(self):
        """Return total spending grouped by category, highest first."""
        self.cursor.execute("""
            SELECT category, SUM(amount) as total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        """)
        return self.cursor.fetchall()

    def get_monthly_totals(self):
        """Return total spending grouped by year-month."""
        self.cursor.execute("""
            SELECT strftime('%Y-%m', date) as month, SUM(amount) as total
            FROM expenses
            GROUP BY month
            ORDER BY month
        """)
        return self.cursor.fetchall()

    def delete_expense(self, expense_id):
        """Delete a single expense by its id. Returns True if a row was deleted."""
        self.cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def close(self):
        self.connection.close()
