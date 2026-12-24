import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

import notes


class NotesTest(unittest.TestCase):
    def setUp(self):
        notes.PATH = os.path.join(tempfile.mkdtemp(), "n.json")

    def run_cli(self, *argv):
        out = io.StringIO()
        with redirect_stdout(out):
            notes.main(list(argv))
        return out.getvalue()

    def test_tag(self):
        self.run_cli("add", "milk", "--tag", "home")
        self.run_cli("add", "report", "--tag", "work")
        self.assertIn("milk", self.run_cli("list", "--tag", "home"))
        self.assertNotIn("report", self.run_cli("list", "--tag", "home"))

    def test_last(self):
        for t in "abc":
            self.run_cli("add", t)
        self.assertEqual(len(self.run_cli("list", "--last", "2").splitlines()), 2)
