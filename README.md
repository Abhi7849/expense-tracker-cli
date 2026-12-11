# 💸 Expense Tracker CLI

![Python](https://img.shields.io/badge/Python-3.x-blue) ![License: MIT](https://img.shields.io/badge/License-MIT-green)

A small, useful command-line expense tracker in Python. Add expenses, list them, and see a summary by category and month. Data is stored in a simple CSV file — no database, no dependencies.

## ✨ Features
- ➕ Add an expense with amount, category, note, and optional date
- 📋 List all expenses, or only one month (`YYYY-MM`)
- 📊 Summary grouped by category, with total — all time or per month
- 🗂️ Plain CSV storage you can open in Excel/Sheets

## 🚀 Usage
```bash
python3 expense_tracker.py add 150 food lunch
python3 expense_tracker.py add 80 travel "bus pass" --date 2026-12-11
python3 expense_tracker.py list
python3 expense_tracker.py list --month 2026-12
python3 expense_tracker.py summary
python3 expense_tracker.py summary --month 2026-12
```
Use a different data file with `--file my.csv` (or set `EXPENSES_FILE`).

## 🖥️ Sample output
```text
$ python3 expense_tracker.py add 150 food lunch --date 2026-12-11
Added ₹150.00 [food] lunch on 2026-12-11
$ python3 expense_tracker.py add 80 travel "bus pass" --date 2026-12-11
Added ₹80.00 [travel] bus pass on 2026-12-11
$ python3 expense_tracker.py add 499 books "python book" --date 2026-12-10
Added ₹499.00 [books] python book on 2026-12-10
$ python3 expense_tracker.py list
2026-12-11  ₹  150.00  food         lunch
2026-12-11  ₹   80.00  travel       bus pass
2026-12-10  ₹  499.00  books        python book
$ python3 expense_tracker.py summary --month 2026-12
Summary (2026-12):
  books        ₹499.00
  food         ₹150.00
  travel       ₹80.00
  TOTAL        ₹729.00
```

## 🧪 Tests
```bash
python3 -m unittest discover -s tests -v
```

## 💡 Try extending it
- Add a monthly budget and warn when you cross it
- Export a monthly report as a text file
- Add `delete` for the last entry

## 📄 License
MIT — free to use and modify.
