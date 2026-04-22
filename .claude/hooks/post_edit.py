#!/usr/bin/env python3
"""Post-edit hook: runs ruff, black, and pytest on modified Python files."""
import json
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str], cwd: str | None = None) -> tuple[int, str]:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    return result.returncode, result.stdout + result.stderr


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    file_path = data.get("file_path", "")
    if not file_path.endswith(".py"):
        sys.exit(0)

    path = Path(file_path)
    if not path.exists():
        sys.exit(0)

    issues: list[str] = []

    code, out = run(["ruff", "check", str(path)])
    if code != 0:
        issues.append(f"[ruff] {out.strip()}")

    code, out = run(["black", "--check", "--quiet", str(path)])
    if code != 0:
        issues.append(f"[black] formatting issues in {path.name} — run `black {path.name}` to fix")

    # Run pytest if a tests/ directory exists alongside the edited file
    test_dir = path.parent / "tests"
    if test_dir.is_dir():
        code, out = run(["pytest", str(test_dir), "-q", "--tb=short"], cwd=str(path.parent))
        if code != 0:
            issues.append(f"[pytest]\n{out.strip()}")

    if issues:
        print("\n".join(issues), file=sys.stderr)

    sys.exit(0)  # informational only — never block post-edit


if __name__ == "__main__":
    main()
