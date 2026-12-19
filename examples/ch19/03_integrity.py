import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as connection:
    connection.execute("CREATE TABLE expenses (cents INTEGER NOT NULL CHECK (cents >= 0))")
    connection.execute("INSERT INTO expenses VALUES (100)")
    try:
        connection.execute("INSERT INTO expenses VALUES (-5)")
    except sqlite3.IntegrityError as error:
        print("IntegrityError:", error)
    try:
        connection.execute("INSERT INTO expenses VALUES (NULL)")
    except sqlite3.IntegrityError as error:
        print("IntegrityError:", error)
    print(connection.execute("SELECT * FROM expenses").fetchall())
