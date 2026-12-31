"""English CLI text, stable machine identifiers, and report recognition."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


CLI = Path(__file__).resolve().parents[1] / "mimi.py"
MACHINE_NAME = "Mimi (\u54aa\u54aa\u5927\u738b)"
HAN = r"[\u3400-\u4dbf\u4e00-\u9fff]"


class EnglishCLI(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        home = self.root / "home"
        home.mkdir()
        # Path.home() uses USERPROFILE on Windows and HOME on POSIX.
        self.env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        self.sample = self.root / "example.py"
        self.sample.write_text("answer = 42\n", encoding="utf-8")

    def cli(self, *args):
        proc = subprocess.run(
            [sys.executable, "-I", "-B", "-X", "utf8", str(CLI), *args],
            cwd=self.root, env=self.env, capture_output=True, timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8"))
        return proc.stdout.decode("utf-8")

    def test_utf8_text_banner(self):
        text = self.cli("scan", self.sample.name)
        # Only the banner is fixed copy. User paths in the body can contain Han.
        banner = text.partition("\n")[0]
        self.assertTrue(banner.startswith("Mimi v"), banner)
        self.assertIn("[License: Mimi-NC-1.0]", banner)
        self.assertNotRegex(banner, HAN)

    def test_english_version_help_and_empty_home(self):
        for command, expected in (
            ("version", "Mimi v"),
            ("--help", "scan"),
            ("scan", "no default local skill directories found"),
        ):
            with self.subTest(command=command):
                text = self.cli(command)
                self.assertIn(expected, text)
                self.assertNotRegex(text, HAN)

    def test_json_and_sarif_keep_machine_name(self):
        report = json.loads(self.cli("scan", self.sample.name, "--format", "json"))
        self.assertEqual(report["tool"], MACHINE_NAME)
        sarif = json.loads(self.cli("scan", self.sample.name, "--format", "sarif"))
        self.assertEqual(sarif["runs"][0]["tool"]["driver"]["name"], MACHINE_NAME)

    def test_json_output_file(self):
        output = self.root / "report.json"
        stdout = self.cli("scan", self.sample.name, "--format", "json", "-o", output.name)
        self.assertEqual(stdout, "")
        report = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(report["tool"], MACHINE_NAME)
        self.assertEqual(report["total_files"], 1)

    def test_text_report_recognition(self):
        may_replace = runpy.run_path(str(CLI))["_error_may_replace"]
        path = self.root / "report.txt"
        legacy = (
            "\U0001f431 \u54aa\u54aa\u5927\u738b (Mimi v1.1.2-rc8) \u00b7 "
            "\u4e13\u641e\u4e00\u5207\u82b1\u91cc\u80e1\u54e8 [License: Mimi-NC-1.0]\n"
        )
        for label, text, expected in (
            ("legacy", legacy, True),
            ("current", self.cli("scan", self.sample.name), True),
            ("user notes", "Mimi version notes for our team\n", False),
        ):
            with self.subTest(label=label):
                path.write_text(text, encoding="utf-8")
                self.assertIs(may_replace(str(path)), expected)
