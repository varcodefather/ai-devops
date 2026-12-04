"""Exercise hook wrapper with real JSON input and isolated test projects."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SOLUTION = Path(__file__).resolve().parent / "solution"
WRAPPER = SOLUTION / "run_tests_hook.py"


def invoke(project: Path, tool_name: str, file_path: str) -> subprocess.CompletedProcess[str]:
    payload = {"tool_name": tool_name, "tool_input": {"file_path": file_path}}
    return subprocess.run(
        [sys.executable, str(project / "run_tests_hook.py")],
        input=json.dumps(payload),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="test-hook-rehearsal-") as temp:
        root = Path(temp)
        project = root / "project"
        project.mkdir()
        shutil.copy2(WRAPPER, project / "run_tests_hook.py")
        (project / "test_fixture.py").write_text(
            "import unittest\n"
            "class Fixture(unittest.TestCase):\n"
            "    def test_expected(self):\n"
            "        self.assertEqual(2 + 2, 4)\n",
            encoding="utf-8",
        )

        passed = invoke(project, "Edit", str(project / "app.py"))
        print(f"pass fixture: exit {passed.returncode}; {'Focused tests passed.' in passed.stdout}")

        (project / "test_fixture.py").write_text(
            "import unittest\n"
            "class Fixture(unittest.TestCase):\n"
            "    def test_expected(self):\n"
            "        self.assertEqual(2 + 2, 5)\n",
            encoding="utf-8",
        )
        shutil.rmtree(project / "__pycache__", ignore_errors=True)
        failed = invoke(project, "Write", str(project / "app.py"))
        print(f"fail fixture: exit {failed.returncode}; {'AssertionError' in failed.stderr}")

        outside = invoke(project, "Edit", str(root / "outside.py"))
        print(f"outside fixture: exit {outside.returncode}; no tests run: {not outside.stdout and not outside.stderr}")

        if passed.returncode != 0 or failed.returncode != 2 or outside.returncode != 0:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
