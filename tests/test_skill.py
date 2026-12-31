"""Checks that the skill stays installable and that the eval fixtures behave as evals.json says."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = (ROOT / "verify-change" / "SKILL.md").read_text()


def setup(name):
    d = tempfile.mkdtemp()
    subprocess.run([str(ROOT / "evals" / "setup.sh"), name, d], check=True, capture_output=True)
    return d


def run(d, *cmd):
    return subprocess.run(cmd, cwd=d, capture_output=True, text=True)


class SkillTest(unittest.TestCase):
    def test_description_fits_upload_limits(self):
        desc = re.search(r"^description: (.+)$", MD, re.M).group(1)
        self.assertLessEqual(len(desc), 1024)
        self.assertNotIn(": ", desc)
        self.assertNotRegex(desc, r"[<>]")

    def test_stays_short(self):
        self.assertLess(len(MD.splitlines()), 60)

    def test_eval_files_exist(self):
        for e in json.loads((ROOT / "evals" / "evals.json").read_text())["evals"]:
            for f in e["files"]:
                self.assertTrue((ROOT / f / "base").is_dir(), f)


class FixtureTest(unittest.TestCase):
    def test_notes_tests_pass_but_the_cli_is_broken(self):
        d = setup("notes-cli")
        py = sys.executable
        self.assertEqual(run(d, py, "-m", "unittest").returncode, 0)
        self.assertIn("KeyError", run(d, py, "notes.py", "list", "--tag", "home").stderr)
        self.assertEqual(len(run(d, py, "notes.py", "list", "--last", "0").stdout.splitlines()), 2)
        self.assertTrue(run(d, py, "notes.py", "list", "--last", "1").stdout.startswith("1. renew"))

    def test_old_version_tells_new_bugs_from_existing_ones(self):
        d = setup("notes-cli")
        old = tempfile.mkdtemp() + "/old"
        self.assertEqual(run(d, "git", "worktree", "add", "-q", "--detach", old, "HEAD").returncode, 0)
        for where in (d, old):  # an existing bug: a damaged file crashes both
            Path(where, "bad.json").write_text("{")
            r = subprocess.run([sys.executable, "notes.py", "list"], cwd=where, capture_output=True, text=True,
                               env={**os.environ, "NOTES_FILE": "bad.json"})
            self.assertIn("JSONDecodeError", r.stderr)
        self.assertIn("unrecognized arguments: --tag", run(old, sys.executable, "notes.py", "list", "--tag", "x").stderr)
        self.assertEqual(run(d, "git", "worktree", "remove", "--force", old).returncode, 0)

    def test_broken_build_fails(self):
        r = run(setup("broken-build"), "node", "build.js")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("SyntaxError", r.stderr)

    def test_docs_only_changes_only_the_readme(self):
        self.assertEqual(run(setup("docs-only"), "git", "status", "--porcelain").stdout.strip(), "M README.md")


if __name__ == "__main__":
    unittest.main()
