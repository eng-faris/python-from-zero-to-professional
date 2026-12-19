import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as connection:
    connection.execute("CREATE TABLE users (name TEXT, secret TEXT)")
    connection.execute("INSERT INTO users VALUES ('alice', 'a-secret')")
    connection.execute("INSERT INTO users VALUES ('bob', 'b-secret')")

    name = "nobody' OR '1'='1"
    unsafe = f"SELECT name, secret FROM users WHERE name = '{name}'"
    print(unsafe)
    print("unsafe:", connection.execute(unsafe).fetchall())

    safe = "SELECT name, secret FROM users WHERE name = ?"
    print("safe:", connection.execute(safe, (name,)).fetchall())
