"""todo_72 单元测试。"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

import todo


class TestTodo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.original_data_file = todo.DATA_FILE
        todo.DATA_FILE = os.path.join(self.tmp.name, "tasks.json")

    def tearDown(self):
        todo.DATA_FILE = self.original_data_file
        self.tmp.cleanup()

    def _read(self):
        with open(todo.DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    def test_add_task(self):
        todo.add_task("写报告")
        tasks = self._read()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["content"], "写报告")
        self.assertFalse(tasks[0]["done"])

    def test_done_task(self):
        todo.add_task("任务一")
        todo.done_task(1)
        tasks = self._read()
        self.assertTrue(tasks[0]["done"])

    def test_delete_task(self):
        todo.add_task("任务一")
        todo.add_task("任务二")
        todo.delete_task(1)
        tasks = self._read()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["id"], 2)

    def test_add_priority(self):
        todo.add_task("紧急任务", priority="高")
        tasks = self._read()
        self.assertEqual(tasks[0]["priority"], "高")

    def test_add_due_date(self):
        todo.add_task("提交报告", due="2026-11-20")
        tasks = self._read()
        self.assertEqual(tasks[0]["due"], "2026-11-20")

    def test_id_increments(self):
        todo.add_task("a")
        todo.add_task("b")
        todo.delete_task(1)
        todo.add_task("c")
        tasks = self._read()
        ids = [t["id"] for t in tasks]
        self.assertIn(3, ids)


if __name__ == "__main__":
    unittest.main()
