"""Checks bin/impeccable, the stable path to the impeccable CLI of the Claude Code plugin.

Run: bin/test. No network: every test uses a fake launcher in a temp HOME.
"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

WRAPPER = Path(__file__).resolve().parent.parent / "bin" / "impeccable"


def run(home, *args):
    env = {"HOME": str(home), "PATH": os.environ["PATH"]}
    return subprocess.run([str(WRAPPER), *args], env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)


def fake_launcher(home, version):
    folder = home / ".claude/plugins/cache/impeccable/impeccable" / version / "skills/impeccable/scripts"
    folder.mkdir(parents=True)
    launcher = folder / "impeccable"
    launcher.write_text(f'#!/bin/sh\necho "{version}"\nprintf "%s\\n" "$@"\n')
    launcher.chmod(0o755)
    return folder.parents[2]


class Wrapper(unittest.TestCase):
    def test_runs_the_newest_version_with_the_arguments(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            for version in ("4.9.0", "4.13.1", "4.13.0"):
                fake_launcher(home, version)
            out = run(home, "detect", "--json", "a b.svelte")
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(out.stdout.splitlines(), ["4.13.1", "detect", "--json", "a b.svelte"])

    def test_skips_a_version_that_claude_code_no_longer_uses(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            fake_launcher(home, "4.13.1")
            (fake_launcher(home, "4.14.0") / ".orphaned_at").write_text("1796000000000")
            out = run(home, "detect")
            self.assertEqual(out.stdout.splitlines(), ["4.13.1", "detect"])

    def test_keeps_the_exit_code_of_the_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            fake_launcher(home, "4.13.1")
            launcher = home / ".claude/plugins/cache/impeccable/impeccable/4.13.1/skills/impeccable/scripts/impeccable"
            launcher.write_text("#!/bin/sh\nexit 3\n")
            self.assertEqual(run(home, "detect").returncode, 3)

    def test_fails_with_a_reason_when_no_plugin_is_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = run(Path(tmp), "detect")
            self.assertEqual(out.returncode, 127)
            self.assertIn("plugin is not installed", out.stderr)


if __name__ == "__main__":
    unittest.main()
