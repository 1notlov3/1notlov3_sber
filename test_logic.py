import sqlite3
import os
import db_utils

def test_logic():
    print("Testing logic...")

    # 1. Connection
    try:
        conn = db_utils.get_connection()
        print("Database connection successful.")
    except Exception as e:
        print(f"Database connection failed: {e}")
        return

    cursor = conn.cursor()

    # 2. Check User
    telephone = "89999999999"
    password = "123456"
    print(f"Checking user {telephone}...")
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?", (telephone, password))
    user = cursor.fetchone()
    if user:
        print("User found.")
        user_id = user[0]
        login = user[3]
    else:
        print("User NOT found.")
        return

    # 3. Check Balance Retrieval (as in cards.py)
    print(f"Checking balance for login {login}...")
    cursor.execute("SELECT Балланс_карты FROM Карты JOIN Пользователи ON Карты.id_пользователя = Пользователи.id_пользователя WHERE Пользователи.Логин = ?", (login,))
    result = cursor.fetchall()
    if result:
        print(f"Balance retrieved: {result[0][0]}")
    else:
        print("Balance NOT retrieved.")
        return

    # 4. Simulate Transfer (as in sberpay.py)
    amount = 100.0
    print(f"Simulating transfer of {amount} to {telephone}...")

    # Get initial balance
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (user_id,))
    initial_balance = cursor.fetchone()[0]
    print(f"Initial balance: {initial_balance}")

    # Transfer
    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, user_id))
    conn.commit()

    # Get final balance
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (user_id,))
    final_balance = cursor.fetchone()[0]
    print(f"Final balance: {final_balance}")

    if final_balance == initial_balance + amount:
        print("Transfer successful.")
    else:
        print("Transfer FAILED.")

    conn.close()
    print("Test complete.")

if __name__ == "__main__":
    test_logic()
