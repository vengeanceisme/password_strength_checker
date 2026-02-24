import unittest
from password_checker import PasswordStrengthChecker


class TestPasswordStrengthChecker(unittest.TestCase):
    """Unit tests for password strength checker."""
    
    def setUp(self):
        """Initialize checker for each test."""
        self.checker = PasswordStrengthChecker()
    
    def test_weak_password(self):
        """Test detection of weak passwords."""
        result = self.checker.analyze_password("pass")
        self.assertLess(result['score'], 3)
    
    def test_common_password(self):
        """Test detection of commonly used passwords."""
        result = self.checker.analyze_password("password123")
        self.assertEqual(result['score'], 0)
        self.assertTrue(result['is_common_password'])
    
    def test_strong_password(self):
        """Test recognition of strong passwords."""
        result = self.checker.analyze_password("Secure#Pass123")
        self.assertGreaterEqual(result['score'], 4)
    
    def test_sequential_patterns(self):
        """Test detection of sequential character patterns."""
        result = self.checker.analyze_password("Abcdef123!!")
        self.assertTrue(result['weak_patterns_detected'])
    
    def test_repeating_characters(self):
        """Test detection of repeating characters."""
        result = self.checker.analyze_password("Passs111!!!")
        self.assertTrue(result['weak_patterns_detected'])
    
    def test_uppercase_detection(self):
        """Test uppercase letter detection."""
        self.assertEqual(self.checker.check_uppercase("Hello"), 1)
        self.assertEqual(self.checker.check_uppercase("hello"), 0)
    
    def test_lowercase_detection(self):
        """Test lowercase letter detection."""
        self.assertEqual(self.checker.check_lowercase("HELLO"), 0)
        self.assertEqual(self.checker.check_lowercase("Hello"), 1)
    
    def test_digit_detection(self):
        """Test digit detection."""
        self.assertEqual(self.checker.check_digits("Password123"), 1)
        self.assertEqual(self.checker.check_digits("Password"), 0)
    
    def test_special_char_detection(self):
        """Test special character detection."""
        self.assertEqual(self.checker.check_special_chars("Pass!123"), 1)
        self.assertEqual(self.checker.check_special_chars("Pass123"), 0)
    
    def test_length_scoring(self):
        """Test length-based scoring."""
        self.assertEqual(self.checker.check_length("short"), 0)
        self.assertEqual(self.checker.check_length("password1"), 1)
        self.assertEqual(self.checker.check_length("password1234"), 2)
        self.assertEqual(self.checker.check_length("verylongpasswordoverrequirement"), 3)
    
    def test_password_feedback(self):
        """Test that feedback is provided."""
        result = self.checker.analyze_password("weak")
        self.assertGreater(len(result['feedback']), 0)


if __name__ == "__main__":
    unittest.main()
