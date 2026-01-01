import sqlite3
import os

DB_FILE = "database.db"

def create_connection(db_file=DB_FILE):
    """ create a database connection to the SQLite database
        specified by db_file
    :param db_file: database file
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        conn.row_factory = sqlite3.Row
    except sqlite3.Error as e:
        print(e)

    return conn

def initialize_db(db_file=DB_FILE):
    conn = create_connection(db_file)
    if conn is not None:
        create_tables(conn)
        # Check if empty, if so, populate with dummy data
        cur = conn.cursor()
        cur.execute("SELECT count(*) FROM Пользователи")
        if cur.fetchone()[0] == 0:
            populate_dummy_data(conn)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

def create_tables(conn):
    try:
        c = conn.cursor()

        # Create Пользователи table
        c.execute("""
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT NOT NULL UNIQUE,
                Пароль TEXT NOT NULL,
                Логин TEXT NOT NULL
            );
        """)

        # Create Карты table
        c.execute("""
            CREATE TABLE IF NOT EXISTS Карты (
                id_пользователя INTEGER,
                Балланс_карты REAL DEFAULT 0,
                Балланс_счета REAL DEFAULT 0,
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
            );
        """)

        # Create Балланс view
        c.execute("DROP VIEW IF EXISTS Балланс")
        c.execute("""
            CREATE VIEW Балланс AS
            SELECT
                p.Логин,
                k.Балланс_карты,
                k.Балланс_счета
            FROM Пользователи p
            JOIN Карты k ON p.id_пользователя = k.id_пользователя
        """)

        conn.commit()
    except sqlite3.Error as e:
        print(e)

def populate_dummy_data(conn):
    try:
        c = conn.cursor()
        # Add a test user
        # Phone: 89000000000, Pass: 12345, Login: User1
        c.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                  ('89000000000', '12345', 'Иван Иванович И.'))
        user_id = c.lastrowid

        c.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                  (user_id, 50000.0, 10000.0))

        conn.commit()
        print("Dummy data populated.")
    except sqlite3.Error as e:
        print(e)

if __name__ == '__main__':
    initialize_db()
