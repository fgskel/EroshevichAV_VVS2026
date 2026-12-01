import sqlite3

conn = sqlite3.connect("bank.db")

crs = conn.cursor()

sql = "SELECT id, balance FROM users WHERE login = ? AND password = ?"
crs.execute(sql, ('admin', '1234'))

result = crs.fetchone()

conn.close()

if result != None:
    print(f"Успех! ID: {result[0]}, Баланс: {result[1]}")
else:
    print("Ошибка: неверный логин или пароль")

