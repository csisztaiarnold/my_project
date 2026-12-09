"""Basic tests for todo.py. Run with: python3 -m unittest"""
import tempfile
import unittest
from pathlib import Path

import todo


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        todo.DB = Path(self.tmp.name) / "todos.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_and_done(self):
        todo.main(["add", "Write", "tests"])
        todo.main(["done", "1"])
        self.assertEqual(todo.load(), [{"text": "Write tests", "done": True}])

    def test_remove(self):
        todo.main(["add", "Temp"])
        todo.main(["remove", "1"])
        self.assertEqual(todo.load(), [])


if __name__ == "__main__":
    unittest.main()
