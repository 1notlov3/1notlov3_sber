import unittest
import os
import db_utils
import sqlite3

class TestDBInteraction(unittest.TestCase):
    def setUp(self):
        # Ensure DB is initialized
        db_utils.init_db()
        self.conn = db_utils.get_connection()
        self.cursor = self.conn.cursor()
        self.phone = '89999999999'
        self.password = '123456'
        self.login = 'TestUser'

    def tearDown(self):
        self.conn.close()

    def test_login_query(self):
        # login.py
        # cursor.execute(f"SELECT * FROM Пользователи WHERE Телефон = '{telephone}' And Пароль = '{password}'")
        query = "SELECT * FROM Пользователи WHERE Телефон = ? And Пароль = ?"
        self.cursor.execute(query, (self.phone, self.password))
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[1], self.phone)
        self.assertEqual(result[2], self.password)
        self.assertEqual(result[3], self.login)

    def test_home_query(self):
        # home.py
        # cursor.execute(f"SELECT Логин FROM Пользователи WHERE Телефон = '{telephone}'")
        query = "SELECT Логин FROM Пользователи WHERE Телефон = ?"
        self.cursor.execute(query, (self.phone,))
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertEqual(result[0], self.login)

    def test_cards_query(self):
        # cards.py
        # cursor.execute(f"SELECT Балланс_карты FROM Балланс WHERE Логин = '{clean_log}'")
        query = "SELECT Балланс_карты FROM Балланс WHERE Логин = ?"
        self.cursor.execute(query, (self.login,))
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        # Check if balance is float
        self.assertIsInstance(result[0], float)

    def test_count_query(self):
        # count.py
        # cursor.execute(f"SELECT Балланс_счета FROM Балланс WHERE Логин = '{clean_log}'")
        query = "SELECT Балланс_счета FROM Балланс WHERE Логин = ?"
        self.cursor.execute(query, (self.login,))
        result = self.cursor.fetchone()
        self.assertIsNotNone(result)
        self.assertIsInstance(result[0], float)

    def test_sberpay_update(self):
        # sberpay.py
        # Get user id
        self.cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", (self.phone,))
        user_id = self.cursor.fetchone()[0]

        # Get initial balance
        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (user_id,))
        initial_balance = self.cursor.fetchone()[0]

        amount = 100
        # Update
        self.cursor.execute("UPDATE Карты SET Балланс_карты = Балланс_карты + ? WHERE id_пользователя = ?", (amount, user_id))
        self.conn.commit()

        # Check new balance
        self.cursor.execute("SELECT Балланс_карты FROM Карты WHERE id_пользователя = ?", (user_id,))
        new_balance = self.cursor.fetchone()[0]

        self.assertEqual(new_balance, initial_balance + amount)

if __name__ == '__main__':
    unittest.main()
