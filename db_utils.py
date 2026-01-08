import sqlite3
import os

DB_NAME = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DB_NAME):
        conn = get_db_connection()
        cursor = conn.cursor()

        # Create Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT UNIQUE,
                Пароль TEXT,
                Логин TEXT
            )
        ''')

        # Create Cards table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Карты (
                id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
                id_пользователя INTEGER,
                Балланс_карты REAL,
                Балланс_счета REAL,
                FOREIGN KEY(id_пользователя) REFERENCES Пользователи(id_пользователя)
            )
        ''')

        # Create View
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS Балланс AS
            SELECT p.Логин, k.Балланс_карты, k.Балланс_счета
            FROM Пользователи p
            JOIN Карты k ON p.id_пользователя = k.id_пользователя
        ''')

        # Add dummy data
        try:
            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                           ('89999999999', '123456', 'TestUser'))
            user_id = cursor.lastrowid
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, 10000.0, 50000.0))
            conn.commit()
            print("Database initialized with dummy data.")
        except sqlite3.IntegrityError:
            print("Dummy data already exists.")

        conn.close()

if __name__ == '__main__':
    init_db()
