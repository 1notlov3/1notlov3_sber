import sqlite3
import os

DB_NAME = "database.db"

def get_db_connection():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_NAME)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_NAME)

    conn = sqlite3.connect(db_path)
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
        id_пользователя INTEGER,
        Балланс_карты REAL,
        Балланс_счета REAL,
        FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
    )
    ''')

    # Create Балланс view if it doesn't exist
    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
    CREATE VIEW Балланс AS
    SELECT p.id_пользователя, p.Логин, k.Балланс_карты, k.Балланс_счета
    FROM Пользователи p
    JOIN Карты k ON p.id_пользователя = k.id_пользователя
    ''')

    # Check if we need to populate dummy data
    cursor.execute("SELECT COUNT(*) FROM Пользователи")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89000000000', '12345', 'User'))
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 2000.0, 50.0))
        conn.commit()
        print("Initialized database with dummy data.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
