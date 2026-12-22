import json
from pathlib import Path
import tempfile
import unittest
import app


class Tests(unittest.TestCase):
    def test_journey_and_recovery(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            self.assertTrue(app.run(folder, "item tea 120") == {"price":120,"visible":True})
            self.assertTrue(app.run(folder, "item pie 240")["price"] == 240)
            self.assertTrue(app.run(folder, "hide pie")["visible"] is False)
            self.assertTrue(app.run(folder, "menu") == {"tea":120})
            original = app.app.run(folder, "show")
            app.app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.app.run(folder, "show")
            self.assertEqual(app.app.run(folder, "restore"), original)
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                app.app.run(folder, "unknown-command")
            self.assertEqual(app.app.run(folder, "show"), original)


if __name__ == "__main__":
    unittest.main()
