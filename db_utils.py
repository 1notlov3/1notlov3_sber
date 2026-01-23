import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database."""
    db_path = os.path.join(os.path.dirname(__file__), DB_NAME)
    if not os.path.exists(db_path):
        initialize_db()
    return sqlite3.connect(db_path)

def initialize_db():
    """Initializes the database with tables and default data."""
    db_path = os.path.join(os.path.dirname(__file__), DB_NAME)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create Пользователи table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT UNIQUE NOT NULL,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    # Create Карты table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER NOT NULL,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Insert default test user if not exists
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 50000.0, 10000.0))
        print("Default user created.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    initialize_db()
    print("Database initialized.")
