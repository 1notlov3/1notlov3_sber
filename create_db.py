import sqlite3
import os

# Define the database file path
db_path = 'database.db'

# Remove existing database if it exists to start fresh
if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create table Пользователи
cursor.execute('''
CREATE TABLE IF NOT EXISTS Пользователи (
    id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
    Телефон TEXT NOT NULL,
    Пароль TEXT NOT NULL,
    Логин TEXT NOT NULL
)
''')

# Create table Балланс
cursor.execute('''
CREATE TABLE IF NOT EXISTS Балланс (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Логин TEXT NOT NULL,
    Балланс_карты REAL DEFAULT 0,
    Балланс_счета REAL DEFAULT 0
)
''')

# Create table Карты
cursor.execute('''
CREATE TABLE IF NOT EXISTS Карты (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_пользователя INTEGER NOT NULL,
    Балланс_карты REAL DEFAULT 0,
    FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
)
''')

# Insert dummy data
users = [
    ('89999999999', '123', 'Ivan'),
    ('88005553535', '123', 'Petr')
]

cursor.executemany('INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)', users)

# Get inserted user IDs
cursor.execute('SELECT id_пользователя, Логин FROM Пользователи')
db_users = cursor.fetchall()

for user_id, login in db_users:
    # Insert into Балланс
    # Initial balance 10000 for cards, 5000 for account
    cursor.execute('INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)', (login, 10000.0, 5000.0))

    # Insert into Карты
    cursor.execute('INSERT INTO Карты (id_пользователя, Балланс_карты) VALUES (?, ?)', (user_id, 10000.0))

conn.commit()
conn.close()

print(f"Database {db_path} created successfully with dummy data.")
