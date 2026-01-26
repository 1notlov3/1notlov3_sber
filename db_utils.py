import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database. Initializes it if it doesn't exist."""
    db_exists = os.path.exists(DB_NAME)
    conn = sqlite3.connect(DB_NAME)
    if not db_exists:
        initialize_db(conn)
    return conn

def initialize_db(conn=None):
    """Initializes the database with tables and default data."""
    should_close = False
    if conn is None:
        conn = sqlite3.connect(DB_NAME)
        should_close = True

    cursor = conn.cursor()

    # Create Пользователи table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL UNIQUE,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    # Create Карты table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY(id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Check if test user exists
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        # Insert test user
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid

        # Insert card balance for test user
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 10000.0, 50000.0))
        print("Default user and card initialized.")
    else:
        # print("Default user already exists.")
        pass

    conn.commit()

    if should_close:
        conn.close()

if __name__ == '__main__':
    initialize_db()
