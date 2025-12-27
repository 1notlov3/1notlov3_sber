import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_NAME)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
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
    # Adding foreign key constraint although sqlite ignores it by default unless PRAGMA foreign_keys = ON;
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_пользователя INTEGER PRIMARY KEY,
            Балланс_карты REAL DEFAULT 0.0,
            Балланс_счета REAL DEFAULT 0.0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
        )
    ''')

    # Create Балланс view
    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT
            P.Логин,
            K.Балланс_карты,
            K.Балланс_счета
        FROM Пользователи P
        JOIN Карты K ON P.id_пользователя = K.id_пользователя
    ''')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
