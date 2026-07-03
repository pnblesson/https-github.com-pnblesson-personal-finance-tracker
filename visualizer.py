"""
visualizer.py
-------------
Turns raw database rows into charts using matplotlib.
Kept separate from database.py so each file has ONE job
(this is the "Single Responsibility" idea you'll hear a lot in OOP).
"""

import matplotlib.pyplot as plt


class Visualizer:
    def __init__(self, output_dir="."):
        self.output_dir = output_dir

    def plot_category_breakdown(self, category_data, filename="category_breakdown.png"):
        """
        category_data: list of (category, total) tuples.
        Produces a pie chart showing where money is going.
        """
        if not category_data:
            print("No data to plot yet — add some expenses first.")
            return None

        categories = [row[0] for row in category_data]
        totals = [row[1] for row in category_data]

        plt.figure(figsize=(7, 7))
        plt.pie(totals, labels=categories, autopct="%1.1f%%", startangle=90)
        plt.title("Spending by Category")
        plt.axis("equal")

        path = f"{self.output_dir}/{filename}"
        plt.savefig(path, bbox_inches="tight")
        plt.close()
        return path

    def plot_monthly_trend(self, monthly_data, filename="monthly_trend.png"):
        """
        monthly_data: list of (year-month, total) tuples.
        Produces a line chart showing spending over time.
        """
        if not monthly_data:
            print("No data to plot yet — add some expenses first.")
            return None

        months = [row[0] for row in monthly_data]
        totals = [row[1] for row in monthly_data]

        plt.figure(figsize=(9, 5))
        plt.plot(months, totals, marker="o", linewidth=2)
        plt.title("Monthly Spending Trend")
        plt.xlabel("Month")
        plt.ylabel("Total Spent")
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        path = f"{self.output_dir}/{filename}"
        plt.savefig(path)
        plt.close()
        return path
