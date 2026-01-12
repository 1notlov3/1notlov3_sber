import unittest
import os
import db_utils
import sqlite3

class TestDBInteraction(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Ensure a clean slate for testing if needed, or just use the existing one
        db_utils.init_db()

    def test_connection(self):
        conn = db_utils.get_connection()
        self.assertIsInstance(conn, sqlite3.Connection)
        conn.close()

    def test_default_user_exists(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = ?", ('89999999999',))
        user = cursor.fetchone()
        self.assertIsNotNone(user)
        self.assertEqual(user[1], '89999999999') # Телефон
        self.assertEqual(user[2], '123456')      # Пароль
        self.assertEqual(user[3], 'TestUser')    # Логин
        conn.close()

    def test_view_balance(self):
        conn = db_utils.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Балланс WHERE Логин = ?", ('TestUser',))
        balance_row = cursor.fetchone()
        self.assertIsNotNone(balance_row)
        # Check if balance is correct (2000 as per db_utils init)
        self.assertEqual(balance_row[0], 2000)
        conn.close()

if __name__ == '__main__':
    unittest.main()
