import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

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
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER,
            Балланс_карты INTEGER DEFAULT 0,
            Балланс_счета INTEGER DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Create Балланс view
    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT
            Карты.Балланс_карты,
            Карты.Балланс_счета,
            Пользователи.Логин
        FROM Пользователи
        INNER JOIN Карты ON Пользователи.id_пользователя = Карты.id_пользователя
    ''')

    # Insert default user if not exists
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89999999999', '123456', 'TestUser')")
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)", (user_id, 2000, 50))
        print("Default user created.")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
