# Expense Tracker (CLI) — Python + SQLite

A backend-focused CLI app to manage expenses and categories using clean architecture (main/service/storage) with SQLite.

This project focuses on backend fundamentals such as data modeling, service-layer validation, and database-driven reporting rather than UI.


## Features
- Add, list, update (partial update), and delete expenses
- Category management with foreign key relationships
- Delete category safety (prevents deleting categories with expenses)
- Reports:
  - Category summary (total spent + count per category)
  - Date-range summary (total + count between two dates)

## Tech Stack
- Python
- SQLite
- DB Browser for SQLite (used for query testing during development)

## Project Structure
Expense_tracker/
- main.py                  # CLI entry point (input/output only)
- service/
  - expense_service_sql.py     # validation + orchestration (business rules)
- storage/
  - sqlite_db.py                  # DB connection + init_db()
  - sqlite_repo.py         # SQL queries (CRUD + reports)
- data/
  - expenses.db            # SQLite database file
- utils/
  - validators.py          # validate_date(), helpers (if you have)

## Database Schema

### categories
- id (PK)
- name (unique)

### expenses
- id (PK)
- amount (REAL, required)
- category_id (FK -> categories.id, ON DELETE RESTRICT)
- note (TEXT)
- date (TEXT, YYYY-MM-DD)


## How to Run
1. Create and activate a virtual environment (optional but recommended)
2. Install requirements (if you have any)
3. Run:
   python main.py

No external dependencies are required (standard library only).


## Example Usage

### Category Summary Report
Category Summary
----------------------------------------
Category         Total       Count
----------------------------------------
Food             1250.00     6
Transport        0.00        0
Rent             500.00      1
Shopping         300         2 
----------------------------------------

### Date Range Summary
Expense Summary
----------------------------------------
From:  2026-01-01
To:    2026-01-31
Total: 12500.00
Count: 18
----------------------------------------

## What I Learned
- Clean architecture for CLI apps (main/service/storage separation)
- SQLite schema design with PK/FK relationships
- Partial UPDATE implementation using dynamic SQL (SET clause building)
- Writing aggregation reports using JOIN, GROUP BY, SUM, COUNT, COALESCE
- Defensive deletion flow with foreign key RESTRICT

## Future Improvements
- Export reports to CSV
- Add pagination for long expense lists
- Migrate to FastAPI REST API version


## Related Project 
CSV-based version (earlier learning phase):  
https://github.com/DevSaadSaboor/Expense_tracker