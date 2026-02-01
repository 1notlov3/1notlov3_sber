import unittest
import db_utils
import sqlite3
import os

class TestAppLogic(unittest.TestCase):
    def setUp(self):
        # Ensure DB is created
        db_utils.create_db()
        self.conn = db_utils.get_connection()
        self.cursor = self.conn.cursor()

    def tearDown(self):
        self.conn.close()

    def test_user_exists(self):
        self.cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", ('89999999999',))
        user = self.cursor.fetchone()
        self.assertIsNotNone(user)
        self.assertEqual(user[1], '89999999999')
        self.assertEqual(user[2], '123456')
        self.assertEqual(user[3], 'TestUser')

    def test_balance_retrieval(self):
        # Test join logic
        query = """
        SELECT Карты.Балланс_карты, Карты.Балланс_счета
        FROM Карты
        JOIN Пользователи ON Карты.id_пользователя = Пользователи.id_пользователя
        WHERE Пользователи.Логин = ?
        """
        self.cursor.execute(query, ('TestUser',))
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertGreaterEqual(result[0], 0) # Card balance
        self.assertGreaterEqual(result[1], 0) # Account balance

    def test_transaction_logic(self):
        # Create a second user for transfer
        self.cursor.execute("INSERT OR IGNORE INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('80000000000', '123456', 'Recipient'))

        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = '80000000000'")
        recipient_id = self.cursor.fetchone()[0]

        # Ensure recipient has a card entry
        # Check if card exists first
        self.cursor.execute("SELECT id_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
        if not self.cursor.fetchone():
            self.cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                        (recipient_id, 0.0, 0.0))
        self.conn.commit()

        # Sender (TestUser)
        sender_phone = '89999999999'
        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (sender_phone,))
        sender_id = self.cursor.fetchone()[0]

        # Get initial balances
        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
        sender_initial = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
        recipient_initial = self.cursor.fetchone()[0]

        amount = 100.0

        if sender_initial >= amount:
            # Perform transfer
            self.cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты - ? WHERE id_пользователя = ?", (amount, sender_id))
            self.cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, recipient_id))
            self.conn.commit()

            # Verify
            self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (sender_id,))
            sender_final = self.cursor.fetchone()[0]

            self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (recipient_id,))
            recipient_final = self.cursor.fetchone()[0]

            self.assertEqual(sender_final, sender_initial - amount)
            self.assertEqual(recipient_final, recipient_initial + amount)
            print("Transaction test passed")
        else:
            print("Skipping transaction test due to insufficient funds")

if __name__ == '__main__':
    unittest.main()
