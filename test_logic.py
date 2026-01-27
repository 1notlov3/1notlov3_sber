import db_utils
import sqlite3
import os

def test_db_init():
    """Verifies that the database and tables are created."""
    print("Testing DB initialization...")
    db_utils.initialize_db()
    db_utils.populate_db()

    conn = db_utils.get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Пользователи'")
    assert cursor.fetchone(), "Table 'Пользователи' does not exist."

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Карты'")
    assert cursor.fetchone(), "Table 'Карты' does not exist."

    conn.close()
    print("DB initialization OK.")

def test_user_exists():
    """Verifies that the test user exists."""
    print("Testing test user existence...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'TestUser'")
    user = cursor.fetchone()
    assert user, "Test user not found."
    assert user[1] == '89999999999', "Incorrect phone number."

    conn.close()
    print("Test user OK.")

def test_balance():
    """Verifies balance retrieval."""
    print("Testing balance retrieval...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT k.Балланс_карты, k.Балланс_счета
        FROM Карты k
        JOIN Пользователи p ON k.id_пользователя = p.id_пользователя
        WHERE p.Логин = 'TestUser'
    """)
    balance = cursor.fetchone()
    assert balance, "Balance not found."
    assert balance[0] == 10000.0, f"Incorrect card balance: {balance[0]}"
    assert balance[1] == 5000.0, f"Incorrect account balance: {balance[1]}"

    conn.close()
    print("Balance retrieval OK.")

def test_transfer():
    """Verifies money transfer logic."""
    print("Testing transfer logic...")
    conn = db_utils.get_connection()
    cursor = conn.cursor()

    # Create a second user for transfer
    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'User2'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('88888888888', '654321', 'User2'))
        user2_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user2_id, 1000.0, 500.0))
        conn.commit()

    # Get initial balances
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser')")
    sender_bal_before = cursor.fetchone()[0]

    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'User2')")
    recipient_bal_before = cursor.fetchone()[0]

    amount = 500.0

    # Perform transfer
    try:
        cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser')", (amount,))
        cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'User2')", (amount,))
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e

    # Verify balances
    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser')")
    sender_bal_after = cursor.fetchone()[0]

    cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = (SELECT id_пользователя FROM Пользователи WHERE Логин = 'User2')")
    recipient_bal_after = cursor.fetchone()[0]

    assert sender_bal_after == sender_bal_before - amount, f"Sender balance incorrect: {sender_bal_after} != {sender_bal_before - amount}"
    assert recipient_bal_after == recipient_bal_before + amount, f"Recipient balance incorrect: {recipient_bal_after} != {recipient_bal_before + amount}"

    conn.close()
    print("Transfer logic OK.")

if __name__ == "__main__":
    try:
        test_db_init()
        test_user_exists()
        test_balance()
        test_transfer()
        print("All tests passed!")
    except AssertionError as e:
        print(f"Test failed: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
