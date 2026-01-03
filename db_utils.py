import sqlite3
import os

DB_NAME = 'database.db'

def create_connection():
    """Create a database connection to the SQLite database."""
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row  # Allow accessing columns by name
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def init_db():
    """Initialize the database with tables and dummy data if it doesn't exist."""
    conn = create_connection()
    if conn is None:
        return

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
            Балланс_карты TEXT,
            Балланс_счета TEXT,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
        )
    ''')

    # Create Балланс view
    cursor.execute("DROP VIEW IF EXISTS Балланс")
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT p.Логин, k.Балланс_карты, k.Балланс_счета
        FROM Пользователи p
        JOIN Карты k ON p.id_пользователя = k.id_пользователя
    ''')

    # Check if data exists, if not, insert dummy data
    cursor.execute("SELECT COUNT(*) FROM Пользователи")
    if cursor.fetchone()[0] == 0:
        print("Populating database with dummy data...")
        users = [
            ('89001234567', 'password123', 'Ivanov'),
            ('89009876543', 'secret', 'Petrov')
        ]

        for phone, pwd, login in users:
            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)", (phone, pwd, login))
            user_id = cursor.lastrowid

            # Add dummy card data
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, '15000', '50000'))

        conn.commit()

    conn.close()

if __name__ == '__main__':
    init_db()
