import json
from pathlib import Path
import subprocess
import sys
import unittest


APP = Path(__file__).with_name("app.py")


def run_cli(log_text):
    result = subprocess.run(
        [sys.executable, str(APP)],
        input=log_text,
        text=True,
        capture_output=True,
        check=True,
        timeout=5,
    )
    return result.stdout.strip()


class LogSummaryTests(unittest.TestCase):
    def test_uppercase_levels_produce_stable_json(self):
        output = run_cli("INFO service started\nERROR request failed\n")
        self.assertEqual(
            output,
            '{"DEBUG":0,"INFO":1,"WARN":0,"ERROR":1}',
        )

    def test_blank_and_unknown_levels_are_ignored(self):
        output = run_cli("\nTRACE cache detail\nINFO ready\n")
        self.assertEqual(
            output,
            '{"DEBUG":0,"INFO":1,"WARN":0,"ERROR":0}',
        )

    def test_level_names_are_case_insensitive(self):
        output = run_cli("info started\neRrOr failed\n")
        self.assertEqual(
            json.loads(output),
            {"DEBUG": 0, "INFO": 1, "WARN": 0, "ERROR": 1},
        )

    def test_warning_alias_counts_as_warn(self):
        output = run_cli("WARNING disk nearly full\nwarning retry\nWaRnInG slow request\n")
        self.assertEqual(
            json.loads(output),
            {"DEBUG": 0, "INFO": 0, "WARN": 3, "ERROR": 0},
        )


if __name__ == "__main__":
    unittest.main()
