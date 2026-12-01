import unittest

from playlistcli.decorators import count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def say_hello():
            return "Hello"

        say_hello()
        say_hello()

        self.assertEqual(say_hello.call_count, 2)

    def test_retry(self):
        attempts = 0

        @retry(times=3)
        def successful_function():
            nonlocal attempts
            attempts += 1
            return "Success"

        result = successful_function()

        self.assertEqual(result, "Success")
        self.assertEqual(attempts, 1)


if __name__ == "__main__":
    unittest.main()