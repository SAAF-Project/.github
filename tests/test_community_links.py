import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import check_community_links as check


TABLE_HEADING = """# SAAF organization community files

This repository contains fixture documents.

## Published documents

| File | Purpose |
| --- | --- |
"""


class CommunityLinkTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repository = Path(scratch.name).resolve()
        self.git("init", "--quiet")
        for path in check.REQUIRED_TARGETS:
            file = self.repository / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("Fixture document\n", encoding="utf-8")
        self.git("add", "--", *check.REQUIRED_TARGETS)

    def git(self, *args):
        subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args],
                       cwd=self.repository, check=True, capture_output=True)

    def run_check(self, targets=check.REQUIRED_TARGETS, extra_row=""):
        rows = [f"| [Document]({target}) | Fixture. |\n" for target in targets]
        readme = self.repository / "README.md"
        readme.write_text(TABLE_HEADING + "".join(rows) + extra_row, encoding="utf-8")
        self.git("add", "--", "README.md")
        output = io.StringIO()
        with patch.object(check, "REPOSITORY", self.repository), contextlib.redirect_stdout(output):
            status = check.main()
        return status, output.getvalue()

    def test_required_documents_pass(self):
        status, output = self.run_check()
        self.assertEqual(status, 0)
        self.assertIn("verified all 3 tracked destinations", output)

    def test_missing_required_link_fails(self):
        status, output = self.run_check(check.REQUIRED_TARGETS[:-1])
        self.assertEqual(status, 1)
        self.assertIn("needs a link to AUDIT-CRITERIA.md", output)

    def test_malformed_row_fails(self):
        status, output = self.run_check(extra_row="| Document without a link | Fixture. |\n")
        self.assertEqual(status, 1)
        self.assertIn("needs a link to SECURITY.md", output)

    def test_tracked_symlink_fails(self):
        file = self.repository / "AUDIT-CRITERIA.md"
        file.unlink()
        file.symlink_to("SECURITY.md")
        self.git("add", "--", file.name)
        status, output = self.run_check()
        self.assertEqual(status, 1)
        self.assertIn("AUDIT-CRITERIA.md must be a tracked file", output)

    def test_additional_tracked_document_passes(self):
        file = self.repository / "GUIDE.md"
        file.write_text("Fixture guide\n", encoding="utf-8")
        self.git("add", "--", file.name)
        status, output = self.run_check((*check.REQUIRED_TARGETS, file.name))
        self.assertEqual(status, 0)
        self.assertIn("verified all 4 tracked destinations", output)

    def test_additional_untracked_document_fails(self):
        file = self.repository / "GUIDE.md"
        file.write_text("Untracked guide\n", encoding="utf-8")
        status, output = self.run_check((*check.REQUIRED_TARGETS, file.name))
        self.assertEqual(status, 1)
        self.assertIn("GUIDE.md must be a tracked file", output)

    def test_table_row_spacing_cannot_skip_a_destination_check(self):
        rows = ("  | [Guide](GUIDE.md) | Fixture. |\n",
                "[Guide](GUIDE.md) | Fixture.\n",
                "|[Guide](GUIDE.md)|Fixture.|\n")
        for row in rows:
            with self.subTest(row=row):
                status, output = self.run_check(extra_row=row)
                self.assertEqual(status, 1)
                self.assertIn("GUIDE.md must be a tracked file", output)

    def test_only_a_physical_blank_line_ends_the_table(self):
        extra_rows = "\u2028\u2028\n| [Guide](GUIDE.md) | Fixture. |\n"
        status, _ = self.run_check(extra_row=extra_rows)
        self.assertEqual(status, 1)
