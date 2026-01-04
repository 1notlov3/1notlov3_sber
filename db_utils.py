import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database with tables and dummy data if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create table Пользователи
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL UNIQUE,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    # Create table Карты
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_пользователя INTEGER,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Create View Балланс
    # Note: SQLite views are read-only generally, but this aggregates/joins data
    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT
            p.Логин,
            p.Телефон,
            k.Балланс_карты,
            k.Балланс_счета
        FROM Пользователи p
        JOIN Карты k ON p.id_пользователя = k.id_пользователя
    ''')

    # Check if we need to seed data
    cursor.execute("SELECT COUNT(*) FROM Пользователи")
    if cursor.fetchone()[0] == 0:
        print("Seeding database...")
        # Insert dummy user
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89000000000', '12345', 'User'))
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 2000.0, 50.0))

        # Insert another dummy user if needed
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', 'password', 'TestUser'))
        user_id_2 = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id_2, 5000.0, 100.0))

        conn.commit()

    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized.")
