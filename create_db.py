import sqlite3

def create_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Create Пользователи (Users) table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL UNIQUE,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    # Create Балланс (Balance) table
    # Based on usage, it links via Login (Логин)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Балланс (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Логин TEXT NOT NULL,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (Логин) REFERENCES Пользователи (Логин)
        )
    ''')

    # Create Карты (Cards) table
    # Based on sberpay.py usage, it links via id_пользователя
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER NOT NULL,
            Балланс_карты REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
        )
    ''')

    # Insert dummy data
    # Check if user already exists
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        print("Inserting dummy data...")
        # User
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '12345', 'Ivan'))
        user_id = cursor.lastrowid

        # Balance
        cursor.execute("INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       ('Ivan', 10000.0, 50000.0))

        # Cards
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты) VALUES (?, ?)",
                       (user_id, 10000.0))

        conn.commit()
        print("Dummy data inserted.")
    else:
        print("Dummy data already exists.")

    conn.close()
    print("Database initialized.")

if __name__ == "__main__":
    create_db()
