import sqlite3
import os

def create_db():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.db')
    if os.path.exists(db_path):
        os.remove(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create table Пользователи
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT,
            Пароль TEXT,
            Логин TEXT
        )
    ''')

    # Create table Балланс
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Балланс (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Логин TEXT,
            Балланс_карты REAL,
            Балланс_счета REAL
        )
    ''')

    # Create table Карты
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER,
            Балланс_карты REAL
        )
    ''')

    # Insert test data
    cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89991234567', '1234', 'Ivan')")
    user_id = cursor.lastrowid

    cursor.execute("INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета) VALUES ('Ivan', 10000, 5000)")

    cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты) VALUES (?, 10000)", (user_id,))

    conn.commit()
    conn.close()
    print(f"Database created at {db_path}")

if __name__ == '__main__':
    create_db()
