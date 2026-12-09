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

    def test_clear_removes_only_done(self):
        todo.main(["add", "Finished"])
        todo.main(["add", "Open"])
        todo.main(["done", "1"])
        todo.main(["clear"])
        self.assertEqual(todo.load(), [{"text": "Open", "done": False}])

    def test_edit_renames_item(self):
        todo.main(["add", "Buy milk"])
        todo.main(["edit", "1", "Buy", "oat", "milk"])
        self.assertEqual(todo.load(), [{"text": "Buy oat milk", "done": False}])

    def test_undo_reopens_item(self):
        todo.main(["add", "Oops"])
        todo.main(["done", "1"])
        todo.main(["undo", "1"])
        self.assertEqual(todo.load(), [{"text": "Oops", "done": False}])


if __name__ == "__main__":
    unittest.main()
