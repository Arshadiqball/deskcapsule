import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deskcapsule


class DeskCapsuleTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "desk.zip"
            deskcapsule.pack(dest, "/work/app", ["pytest -q"], "https://example.com/pr/1", "Fix the failing test")
            manifest = deskcapsule.unpack(dest)
            self.assertEqual(manifest["cwd"], "/work/app")
            self.assertEqual(manifest["commands"], ["pytest -q"])
            self.assertEqual(manifest["next_step"], "Fix the failing test")

    def test_relative_url_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                deskcapsule.pack(Path(tmp) / "d.zip", "/work", [], "example.com", "next")

    def test_blank_next_step_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                deskcapsule.pack(Path(tmp) / "d.zip", "/work", [], "https://example.com", " ")

    def test_blank_command_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                deskcapsule.pack(Path(tmp) / "d.zip", "/work", ["pytest", " "], "https://example.com", "next")


if __name__ == "__main__":
    unittest.main()
