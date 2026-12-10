# E-commerce Sales ETL Pipeline

An ETL pipeline that extracts sample cart data from the DummyJSON REST API,
cleans it with Pandas, loads it into MySQL and visualizes it in Power BI.

## Tech Stack
Python, Requests, Pandas, SQLAlchemy, MySQL, pytest, Power BI

## Flow
API → Raw JSON → Transform and Validate → MySQL → SQL and Power BI

## Features
- Paginated API extraction with automatic retries
- Data validation and duplicate removal
- Three related tables: products, carts, cart_items
- Upserts inside a transaction, so reruns are safe
- Logging and automated tests

## How to Run
1. `python -m venv venv`
2. `.\venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. Run `sql/create_tables.sql` in MySQL (first run `CREATE DATABASE ecommerce_db;`)
5. Copy `.env.example` to `.env` and add your MySQL password
6. `python main.py`
7. `python -m pytest`

## Dashboard
![Dashboard](dashboard/dashboard.png)

## Note
The data is sample data from DummyJSON, not real customer transactions.
