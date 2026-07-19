# SQL Table Relations Lab

A polished Python + SQL exercise for exploring a relational database through pandas and SQLite. This project loads a set of business-oriented reports from a Northwind-style dataset and makes them available as DataFrames for analysis and testing.

## What this project does

The script in [main.py](main.py) connects to the SQLite database and runs a series of SQL queries that answer practical questions such as:

- Which employees work in Boston?
- Which offices have no assigned employees?
- Which customers have never placed an order?
- Which products are selling the most and how many customers bought them?
- Which employees are associated with high-value customer relationships?

## Project structure

- [main.py](main.py) — SQL queries and report-loading logic
- [test_main.py](test_main.py) — automated tests for the expected outputs
- [data.sqlite](data.sqlite) — SQLite database used by the lab
- [assets/](assets/) — supporting project assets

## Setup

1. Install dependencies:
   ```bash
   pipenv install
   ```

2. Enter the environment:
   ```bash
   pipenv shell
   ```

3. Run the script:
   ```bash
   python main.py
   ```

4. Run the tests:
   ```bash
   pytest
   ```

## Highlights

- Clean, readable SQL query structure
- Reusable report-loading functions
- Friendly, maintainable Python code
- Test coverage for all major report outputs

## Notes

The database is a sample CRM-style dataset, and the queries demonstrate core relational concepts such as joins, grouping, aggregation, and subqueries.

