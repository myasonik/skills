"""Checks how bin/update-vendor picks the newest release tag. No network: `git ls-remote` is a stub."""
import importlib.machinery
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "bin" / "update-vendor"
loader = importlib.machinery.SourceFileLoader("update_vendor", str(SCRIPT))
update_vendor = importlib.util.module_from_spec(importlib.util.spec_from_loader("update_vendor", loader))
loader.exec_module(update_vendor)

TAGS = "\n".join(f"{sha}\trefs/tags/{name}" for sha, name in [
    ("a1", "v9.9.9"), ("a2", "skill-v4.9.0"), ("a3", "skill-v4.13.5"), ("a4", "cli-v7.0.0"),
    ("a5", "skill-v4.13.5-rc1"), ("a6", "v10.0.0"),
])


class Newest(unittest.TestCase):
    def setUp(self):
        self.real = update_vendor.git
        update_vendor.git = lambda *args, cwd=None: TAGS
        self.addCleanup(setattr, update_vendor, "git", self.real)

    def test_a_tag_prefix_follows_only_that_series(self):
        source = {"name": "x", "repo": "o/x", "track": "tag", "tag_prefix": "skill-"}
        self.assertEqual(update_vendor.newest(source), ("skill-v4.13.5", "a3"))

    def test_no_prefix_follows_the_plain_tags(self):
        source = {"name": "x", "repo": "o/x", "track": "tag"}
        self.assertEqual(update_vendor.newest(source), ("v10.0.0", "a6"))

    def test_no_matching_tag_ends_the_run_with_the_prefix_in_the_message(self):
        source = {"name": "x", "repo": "o/x", "track": "tag", "tag_prefix": "docs-"}
        with self.assertRaises(SystemExit) as stop:
            update_vendor.newest(source)
        self.assertIn("docs-vX.Y.Z", str(stop.exception))


if __name__ == "__main__":
    unittest.main()
