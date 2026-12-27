import unittest
from auth import hash_password

class TestAuth(unittest.TestCase):
    def test_hash(self):
        self.assertEqual(hash_password("pass123"), hash_password("pass123"))

if __name__ == '__main__':
    unittest.main()
