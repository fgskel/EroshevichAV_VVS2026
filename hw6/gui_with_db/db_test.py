import sqlite3

conn = sqlite3.connect("bank.db")
crs = conn.cursor()

crs.execute("DROP TABLE IF EXISTS transactions")
crs.execute("DROP TABLE IF EXISTS users")

sql = """

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    balance INTEGER NOT NULL DEFAULT 1000
);
"""

crs.execute(sql)

sql = """

CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    operation_type TEXT NOT NULL,
    amount INTEGER NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
);
"""

crs.execute(sql)

sql = """
INSERT INTO users (login, password, balance)
VALUES(?, ?, ?)
"""
users_to_add = [
    ('admin', '1234', 100000),
    ('plebeian', 'frog1', 999)
]

crs.executemany(sql, users_to_add)

conn.commit()
conn.close()