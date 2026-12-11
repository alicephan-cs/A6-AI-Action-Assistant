import unittest
import database

from pathlib import Path
from tempfile import TemporaryDirectory


class DatabaseTests(unittest.TestCase):

    def setUp(self):
        self.directory = TemporaryDirectory()
        self.original_path = database.DB_PATH

        database.DB_PATH = (
            Path(self.directory.name) / "test.db"
        )

        database.init_db()

        self.task_id = database.save_task(
            "Submit assignment",
            "Friday at 11:59 PM",
            [
                "Include a report",
                "Include a demonstration video"
            ]
        )

    def tearDown(self):
        database.DB_PATH = self.original_path
        self.directory.cleanup()

    def test_save_and_retrieve(self):
        tasks = database.get_tasks()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(
            tasks[0]["title"],
            "Submit assignment"
        )
        self.assertEqual(
            tasks[0]["deadline"],
            "Friday at 11:59 PM"
        )
        self.assertEqual(
            len(tasks[0]["requirements"]),
            2
        )

    def test_edit_task(self):
        result = database.update_task(
            self.task_id,
            "Submit final assignment",
            "Friday at 11:59 PM",
            ["Include a report"]
        )

        self.assertTrue(result)

        task = database.get_tasks()[0]

        self.assertEqual(
            task["title"],
            "Submit final assignment"
        )
        self.assertEqual(
            task["requirements"],
            ["Include a report"]
        )

    def test_complete_task(self):
        database.set_completed(self.task_id, True)

        self.assertTrue(
            database.get_tasks()[0]["completed"]
        )

    def test_reopen_task(self):
        database.set_completed(self.task_id, True)
        database.set_completed(self.task_id, False)

        self.assertFalse(
            database.get_tasks()[0]["completed"]
        )

    def test_delete_task(self):
        self.assertTrue(
            database.delete_task(self.task_id)
        )

        self.assertEqual(database.get_tasks(), [])


if __name__ == "__main__":
    unittest.main()
