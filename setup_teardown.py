import unittest

class TestDatabaseConnection(unittest.TestCase):

    def setUp(self):
        print("\nConnecting to the database...") # This runs before test_1 and before test_2
        self.db = "Connected"

    def tearDown(self):
        print("Disconnecting from the database...") # This runs after test_1 and after test_2

    def test_1_get_user(self):
        print("-> testing get user")
        self.assertEqual(self.db, "Connected")

    def test_2_delete_user(self):
        print("-> testing delete user")
        self.assertEqual(self.db, "Connected")

if __name__ == '__main__':
    unittest.main()