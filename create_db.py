import sqlite3
import os

db_file = "database.db"

if os.path.exists(db_file):
    os.remove(db_file)

conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# Table: Пользователи
cursor.execute('''
CREATE TABLE IF NOT EXISTS Пользователи (
    id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
    Телефон TEXT,
    Пароль TEXT,
    Логин TEXT
)
''')

# Table: Балланс
cursor.execute('''
CREATE TABLE IF NOT EXISTS Балланс (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Логин TEXT,
    Балланс_карты REAL,
    Балланс_счета REAL
)
''')

# Table: Карты
cursor.execute('''
CREATE TABLE IF NOT EXISTS Карты (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_пользователя INTEGER,
    Балланс_карты REAL
)
''')

# Insert dummy data
# User 1
phone = "89000000000"
password = "123"
login = "Иван Иванович И."
user_id = 1
balance_card = 50000.0
balance_account = 100000.0

cursor.execute('''
INSERT INTO Пользователи (id_пользователя, Телефон, Пароль, Логин)
VALUES (?, ?, ?, ?)
''', (user_id, phone, password, login))

cursor.execute('''
INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета)
VALUES (?, ?, ?)
''', (login, balance_card, balance_account))

cursor.execute('''
INSERT INTO Карты (id_пользователя, Балланс_карты)
VALUES (?, ?)
''', (user_id, balance_card))

conn.commit()
conn.close()

print(f"Database {db_file} created successfully with dummy data.")
print(f"User: Phone={phone}, Password={password}")
