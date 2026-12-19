import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as connection:
    connection.execute(
        "CREATE TABLE expenses (id INTEGER PRIMARY KEY, category TEXT NOT NULL, "
        "cents INTEGER NOT NULL)"
    )
    connection.executemany(
        "INSERT INTO expenses (category, cents) VALUES (?, ?)",
        [("food", 1250), ("rent", 80000), ("food", 4999)],
    )
    connection.commit()

    query = (
        "SELECT category, SUM(cents) FROM expenses "
        "GROUP BY category ORDER BY SUM(cents) DESC"
    )
    for row in connection.execute(query):
        print(row)
    print(connection.execute("SELECT COUNT(*) FROM expenses").fetchone())
