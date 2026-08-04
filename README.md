# Expense Tracker CLI

A command-line expense tracker built in Python using SQLite for persistent storage.

## Features

- Add expenses
- View all expenses
- Search expenses
- Update expenses
- Delete expenses
- Category-wise expense summary
- Monthly expense summary

## Technologies Used

- Python
- SQLite3
- SQL (CRUD Operations)
- Parameterized Queries

## Database Schema

| Column | Type | Constraints |
|--------|------|-------------|
| expense_id | INTEGER | PRIMARY KEY |
| amount | REAL | NOT NULL, CHECK(amount > 0) |
| category | TEXT | NOT NULL |
| date | TEXT | NOT NULL |
| description | TEXT | Optional |

## How to Run

```bash
python3 Expense_tracker.py
```

## SQL Concepts Practiced

- CREATE TABLE
- INSERT
- SELECT
- UPDATE
- DELETE
- WHERE
- GROUP BY
- SUM()
- SUBSTR()

## Project Evolution

- Version 1: JSON-based storage
- Version 2: Migrated to SQLite database