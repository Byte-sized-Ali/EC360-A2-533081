import unittest
from auth_service import register_user


class TestAuthService(unittest.TestCase):
    def test_register_user_success(self):
        user = register_user("alice@example.com", "StrongPass123!")
        self.assertEqual(user["email"], "alice@example.com")
        self.assertEqual(user["status"], "pending_verification")
        self.assertTrue(len(user["password_hash"]) > 0)

    def test_weak_password_rejected(self):
        with self.assertRaises(ValueError):
            register_user("alice@example.com", "short")


if __name__ == "__main__":
    unittest.main()
