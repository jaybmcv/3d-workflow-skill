"""Run with Python 3 and Pillow using python evals/test_compare_views.py."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

TOOL = Path(__file__).resolve().parents[1] / "skill" / "scripts" / "compare_views.py"


class CompareViewsTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.before = self.root / "before.png"
        self.after = self.root / "after.png"
        self.diff = self.root / "diff.png"
        self.image = Image.new("RGBA", (4, 5), (0, 0, 0, 255))
        self.image.save(self.before)
        self.image.save(self.after)

    def compare(self, *flags, code=0):
        result = subprocess.run(
            [sys.executable, str(TOOL), str(self.before), str(self.after), str(self.diff), *flags],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        if code != 2:
            return json.loads(result.stdout)

    def test_identical(self):
        result = self.compare("--max-percent", "0")
        self.assertEqual(result["changed_pixels"], 0)
        self.assertIsNone(result["bbox_xyxy_exclusive"])

    def test_one_channel_and_alpha(self):
        self.image.putpixel((1, 2), (0, 5, 0, 255))
        self.image.putpixel((3, 4), (0, 0, 0, 254))
        self.image.save(self.after)
        result = self.compare("--max-percent", "9.9", code=1)
        self.assertEqual(result["changed_percent"], 10)
        self.assertEqual(result["bbox_xyxy_exclusive"], [1, 2, 4, 5])
        with Image.open(self.diff) as mask:
            self.assertEqual(mask.getpixel((1, 2)), 255)
            self.assertEqual(mask.getpixel((3, 4)), 255)
            self.assertEqual(mask.histogram()[0], 18)

    def test_inclusive_limits(self):
        self.image.putpixel((0, 1), (0, 0, 1, 255))
        self.image.putpixel((0, 2), (2, 0, 0, 255))
        self.image.save(self.after)
        result = self.compare("--tolerance", "1", "--max-percent", "5")
        self.assertEqual(result["changed_percent"], 5)
        self.assertEqual(result["bbox_xyxy_exclusive"], [0, 2, 1, 3])

    def test_size_mismatch(self):
        self.image.crop((0, 0, 2, 2)).save(self.after)
        self.compare(code=2)
        self.assertFalse(self.diff.exists())

    def test_preserve_input(self):
        self.diff = self.before
        original = self.before.read_bytes()
        self.compare(code=2)
        self.assertEqual(self.before.read_bytes(), original)

    def test_invalid_limits(self):
        for flags in [("--max-percent", "nan"), ("--tolerance", "256")]:
            self.compare(*flags, code=2)
            self.assertFalse(self.diff.exists())


if __name__ == "__main__":
    unittest.main()
