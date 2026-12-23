import sqlite3

DEFAULT_EMPLOYEES = [
    (1, "Anna Kowalska", "IT", None),
    (2, "Jan Nowak", "Marketing", None),
    (3, "Katarzyna Wiśniewska", "HR", None),
    (4, "Piotr Zieliński", "Finanse", None),
    (5, "Marek Wójcik", "Sprzedaż", None),
]


def seed(conn: sqlite3.Connection) -> None:
    if conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO employees (id, name, department, deskId) VALUES (?, ?, ?, ?)",
            DEFAULT_EMPLOYEES,
        )
