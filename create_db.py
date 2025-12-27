from db_utils import init_db, get_connection
import sqlite3

def create_initial_data():
    init_db()
    conn = get_connection()
    cursor = conn.cursor()

    # Check if user already exists
    phone = '89000000000'
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", (phone,))
    if cursor.fetchone() is None:
        print("Creating test user...")
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       (phone, '123', 'Ivan'))
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 10000.0, 5000.0))
        conn.commit()
        print("Test user created.")
    else:
        print("Test user already exists.")

    conn.close()

if __name__ == '__main__':
    create_initial_data()
