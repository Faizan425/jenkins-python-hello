import unittest
# from hello import greet
from hello import greet

class TestHello(unittest.TestCase):

    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, Jenkins!")

    def test_custom_greeting(self):
        self.assertEqual(greet("Jenkins"), "Hello, Jenkins!")


if __name__ == "__main__":
    unittest.main()
