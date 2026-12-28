# Expense Tracker

A clean Python CLI to log daily expenses, group them by category, view monthly summaries, and export to CSV.

## Features

- Add expenses with amount, category, and optional note
- List expenses (all / by month / by category)
- Monthly summary with totals per category
- Export to CSV
- Data stored in a local JSON file

## Requirements

- Python 3.9+

## Setup

```bash
git clone https://github.com/rsujitha812-svg/expense-tracker.git
cd expense-tracker
pip install -r requirements.txt   # optional; standard library only
```

## Usage

```bash
# Add an expense
python expense_tracker.py add 250 Food "Lunch"

# List all expenses
python expense_tracker.py list

# List by category
python expense_tracker.py list --category Food

# Monthly summary (current month)
python expense_tracker.py summary

# Export to CSV
python expense_tracker.py export expenses.csv
```

## Project structure

```
expense-tracker/
├── expense_tracker.py   # main CLI
├── data/
│   └── expenses.json    # created on first run
├── requirements.txt
└── README.md
```

## License

MIT
