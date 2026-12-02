import unittest

from src.analyzer import (
    calculate_entropy,
    detect_character_pool,
    analyze_length,
)


class TestPasswordAnalyzer(unittest.TestCase):

    def test_lowercase_pool(self):
        self.assertEqual(detect_character_pool("abcdefgh"), 26)

    def test_uppercase_pool(self):
        self.assertEqual(detect_character_pool("ABCDEFGH"), 26)

    def test_digit_pool(self):
        self.assertEqual(detect_character_pool("12345678"), 10)

    def test_mixed_character_pool(self):
        self.assertEqual(detect_character_pool("aB3#xY9!"), 94)

    def test_entropy_calculation(self):
        self.assertAlmostEqual(
            calculate_entropy("abcdefgh"),
            37.6035177451
        )

    def test_empty_password(self):
        self.assertEqual(calculate_entropy(""), 0)

    def test_password_length(self):
        self.assertEqual(analyze_length("abc"), 3)
        self.assertEqual(analyze_length("abcdefgh"), 8)


if __name__ == "__main__":
    unittest.main()
