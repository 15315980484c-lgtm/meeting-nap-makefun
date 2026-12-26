"""Tests for the meeting-nap one-line excuse entry."""

import importlib.util
import pathlib
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
main_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(main_module)


class EntryTests(unittest.TestCase):
    def test_length_in_target_range(self):
        self.assertGreaterEqual(len(main_module.ENTRY), 120)
        self.assertLessEqual(len(main_module.ENTRY), 145)
        self.assertLessEqual(len(main_module.ENTRY), 160)

    def test_single_clean_line(self):
        self.assertNotIn("\n", main_module.ENTRY)
        self.assertNotIn("\r", main_module.ENTRY)
        self.assertEqual(main_module.ENTRY.strip(), main_module.ENTRY)
        lowered = main_module.ENTRY.lower()
        for word in ("damn", "hell", "stupid", "idiot"):
            self.assertNotIn(word, lowered)

    def test_about_dozing_in_meeting(self):
        lowered = main_module.ENTRY.lower()
        self.assertIn("napping", lowered)
        self.assertIn("meeting", lowered)

    def test_validate_accepts_entry(self):
        self.assertEqual(main_module.validate(main_module.ENTRY), main_module.ENTRY)

    def test_validate_rejects_multiline_and_wrong_length(self):
        with self.assertRaises(ValueError):
            main_module.validate("short\nline")
        with self.assertRaises(ValueError):
            main_module.validate("too short")

    def test_main_writes_only_to_output(self):
        written = {}

        class FakePath:
            def __init__(self, value):
                self.value = value
                self.parent = self

            def mkdir(self, parents=False, exist_ok=False):
                written["mkdir"] = (parents, exist_ok)

            def write_text(self, text, encoding=None):
                written["path"] = self.value
                written["text"] = text
                written["encoding"] = encoding

        with mock.patch.object(main_module, "Path", FakePath):
            main_module.main()

        self.assertEqual(written["path"], "/output/entry.txt")
        self.assertEqual(written["text"], main_module.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()
