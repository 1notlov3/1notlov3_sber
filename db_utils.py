import sqlite3
import os

DB_NAME = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_пользователя INTEGER,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    cursor.execute('DROP VIEW IF EXISTS Балланс')

    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT
            T1.Логин,
            T2.Балланс_карты,
            T2.Балланс_счета
        FROM Пользователи AS T1
        JOIN Карты AS T2 ON T1.id_пользователя = T2.id_пользователя
    ''')

    conn.commit()
    conn.close()

def create_dummy_data():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if user exists
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid

        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 25000.0, 50000.0))
        conn.commit()
        print("Dummy data created.")

    conn.close()

def initialize_db():
    create_tables()
    create_dummy_data()

if __name__ == '__main__':
    initialize_db()
