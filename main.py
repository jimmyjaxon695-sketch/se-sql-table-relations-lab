"""SQL table-relations lab.

This module loads a collection of business-focused SQL reports from a SQLite
Northwind-style database and stores them as pandas DataFrames.
The report objects are populated at import time so the existing tests can
continue to reference them directly.
"""

from pathlib import Path
import sqlite3
import pandas as pd

DB_PATH = Path(__file__).with_name("data.sqlite")


def fetch_query(query: str, connection: sqlite3.Connection) -> pd.DataFrame:
    """Execute a SQL query and return a pandas DataFrame."""
    return pd.read_sql_query(query, connection)


def load_reports() -> None:
    """Populate the lab's report DataFrames from the SQLite database."""
    with sqlite3.connect(DB_PATH) as connection:
        globals()["df_boston"] = fetch_query(
            """
            SELECT e.firstName, e.lastName
            FROM employees e
            JOIN offices o ON e.officeCode = o.officeCode
            WHERE o.city = 'Boston'
            """,
            connection,
        )

        globals()["df_zero_emp"] = fetch_query(
            """
            SELECT o.officeCode, o.city, COUNT(e.employeeNumber) AS n_emp
            FROM offices o
            LEFT JOIN employees e ON o.officeCode = e.officeCode
            GROUP BY o.officeCode
            HAVING COUNT(e.employeeNumber) = 0
            """,
            connection,
        )

        globals()["df_employee"] = fetch_query(
            """
            SELECT e.firstName, e.lastName, o.city, o.state
            FROM employees e
            LEFT JOIN offices o ON e.officeCode = o.officeCode
            ORDER BY e.firstName, e.lastName
            """,
            connection,
        )

        globals()["df_contacts"] = fetch_query(
            """
            SELECT c.contactFirstName, c.contactLastName, c.phone, c.salesRepEmployeeNumber
            FROM customers c
            WHERE c.customerNumber NOT IN (SELECT customerNumber FROM orders)
            ORDER BY c.contactLastName
            """,
            connection,
        )

        globals()["df_payment"] = fetch_query(
            """
            SELECT c.contactFirstName, c.contactLastName, p.amount, p.paymentDate
            FROM customers c
            JOIN payments p ON c.customerNumber = p.customerNumber
            ORDER BY CAST(p.amount AS REAL) DESC
            """,
            connection,
        )

        globals()["df_credit"] = fetch_query(
            """
            SELECT e.employeeNumber, e.firstName, e.lastName, COUNT(c.customerNumber) AS numcustomers
            FROM employees e
            JOIN customers c ON e.employeeNumber = c.salesRepEmployeeNumber
            GROUP BY e.employeeNumber
            HAVING AVG(c.creditLimit) > 90000
            ORDER BY numcustomers DESC
            """,
            connection,
        )

        globals()["df_product_sold"] = fetch_query(
            """
            SELECT p.productName, COUNT(od.orderNumber) AS numorders, SUM(od.quantityOrdered) AS totalunits
            FROM products p
            JOIN orderdetails od ON p.productCode = od.productCode
            GROUP BY p.productCode
            ORDER BY totalunits DESC
            """,
            connection,
        )

        globals()["df_total_customers"] = fetch_query(
            """
            SELECT p.productName, p.productCode, COUNT(DISTINCT o.customerNumber) AS numpurchasers
            FROM products p
            JOIN orderdetails od ON p.productCode = od.productCode
            JOIN orders o ON od.orderNumber = o.orderNumber
            GROUP BY p.productCode
            ORDER BY numpurchasers DESC
            """,
            connection,
        )

        globals()["df_customers"] = fetch_query(
            """
            SELECT o.officeCode, o.city, COUNT(DISTINCT c.customerNumber) AS n_customers
            FROM offices o
            JOIN employees e ON o.officeCode = e.officeCode
            JOIN customers c ON e.employeeNumber = c.salesRepEmployeeNumber
            GROUP BY o.officeCode
            """,
            connection,
        )

        globals()["df_under_20"] = fetch_query(
            """
            SELECT DISTINCT e.employeeNumber, e.firstName, e.lastName, o.city, o.officeCode
            FROM orderdetails od
            JOIN orders ord ON od.orderNumber = ord.orderNumber
            JOIN customers c ON ord.customerNumber = c.customerNumber
            JOIN employees e ON c.salesRepEmployeeNumber = e.employeeNumber
            JOIN offices o ON e.officeCode = o.officeCode
            WHERE od.productCode IN (
                SELECT od2.productCode
                FROM orderdetails od2
                JOIN orders ord2 ON od2.orderNumber = ord2.orderNumber
                GROUP BY od2.productCode
                HAVING COUNT(DISTINCT ord2.customerNumber) < 20
            )
            ORDER BY e.lastName
            """,
            connection,
        )


def main() -> None:
    """Load the reports and print a small summary to the console."""
    load_reports()
    print("Loaded SQL reports successfully.")
    print(f"Available report frames: {', '.join(sorted(name for name in globals() if name.startswith('df_')))}")


load_reports()


if __name__ == "__main__":
    main()
