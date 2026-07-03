# Personal Finance Tracker

A command-line personal finance tracker built in Python. Add expenses,
view spending summaries, and generate charts showing where your money goes.

## Features
- Add expenses with category, description, amount, and date
- View all expenses in a formatted table
- View total spending grouped by category
- View monthly spending trends
- Generate a pie chart (spending by category) and a line chart (monthly trend)
- Delete expenses by ID
- Data persists in a local SQLite database (`finance.db`)

## Tech Stack
- **Python 3** — core logic, OOP design
- **SQLite3** — lightweight local database (no server setup needed)
- **Matplotlib** — chart generation

## Project Structure
```
finance_tracker/
├── main.py         # CLI entry point — run this
├── database.py     # Database class: all SQLite operations
├── visualizer.py    # Visualizer class: chart generation
└── README.md
```

## How to Run
```bash
python3 main.py
```

Follow the on-screen menu to add expenses, view summaries, and generate charts.
Charts are saved as `category_breakdown.png` and `monthly_trend.png` in the
project folder.

## What This Project Demonstrates
- Object-oriented design (separate `Database` and `Visualizer` classes,
  each with a single responsibility)
- Working with a real database (SQLite) instead of just in-memory lists
- Basic data aggregation (SQL `GROUP BY`, `SUM`)
- Data visualization with matplotlib
- Input validation and exception handling (e.g., invalid number entry)

## Possible Next Steps
- Add a budget limit per category with warnings when exceeded
- Export data to CSV
- Add editing (not just adding/deleting) of expenses
- Wrap this in a simple web UI using Flask
