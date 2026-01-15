import db_utils
import sqlite3
import os

def test_db():
    print("Testing DB interaction...")

    # Initialize DB
    db_utils.init_db()

    conn = db_utils.get_connection()
    cursor = conn.cursor()

    # Test Login Logic (simulating login.py)
    telephone = '89999999999'
    password = '123456'
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?", (telephone, password))
    user = cursor.fetchone()
    print(f"Login check for {telephone}: {user}")
    assert user is not None, "User should be found"
    assert user[1] == telephone, "Telephone match"

    # Test Balance Logic (simulating cards.py)
    login = 'TestUser'
    cursor.execute("SELECT Балланс_карты FROM Балланс WHERE Логин = ?", (login,))
    balance = cursor.fetchone()
    print(f"Balance check for {login}: {balance}")
    assert balance is not None, "Balance should be found"

    # Setup second user for transfer test
    phone2 = '88888888888'
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", (phone2,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       (phone2, '654321', 'User2'))
        user_id2 = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id2, 1000.0, 500.0))
        conn.commit()
        print("Created User2")

    # Get balances before transfer
    cursor.execute("SELECT Балланс_карты FROM Балланс WHERE Логин = 'TestUser'")
    bal1_before = cursor.fetchone()[0]
    cursor.execute("SELECT Балланс_карты FROM Балланс WHERE Логин = 'User2'")
    bal2_before = cursor.fetchone()[0]

    amount = 100.0
    print(f"Transferring {amount} from TestUser to User2...")

    # Simulate Transfer (Logic from sberpay.py)
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser'")
    id1 = cursor.fetchone()[0]
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'User2'")
    id2 = cursor.fetchone()[0]

    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, id1))
    cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, id2))
    conn.commit()

    # Verify balances
    cursor.execute("SELECT Балланс_карты FROM Балланс WHERE Логин = 'TestUser'")
    bal1_after = cursor.fetchone()[0]
    cursor.execute("SELECT Балланс_карты FROM Балланс WHERE Логин = 'User2'")
    bal2_after = cursor.fetchone()[0]

    print(f"TestUser Balance: {bal1_before} -> {bal1_after}")
    print(f"User2 Balance: {bal2_before} -> {bal2_after}")

    assert bal1_after == bal1_before - amount, "Sender balance incorrect"
    assert bal2_after == bal2_before + amount, "Recipient balance incorrect"

    conn.close()
    print("DB interaction tests passed.")

if __name__ == '__main__':
    test_db()
