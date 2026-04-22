#!/usr/bin/env python3
"""Pre-edit hook: blocks file writes that introduce secrets or API keys."""
import json
import re
import sys

SECRET_PATTERNS = [
    r'(?i)(api[_-]?key|apikey)\s*[=:]\s*["\']?[A-Za-z0-9\-_]{10,}',
    r'(?i)(secret|password|passwd|token)\s*[=:]\s*["\'].{8,}["\']',
    r'(?i)bearer\s+[A-Za-z0-9\-_\.]{20,}',
    r'sk-[A-Za-z0-9]{32,}',
    r'(?i)-----BEGIN (RSA |EC )?PRIVATE KEY-----',
]


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    # Edit tool sends new_string; Write tool sends content
    content = data.get("new_string") or data.get("content") or ""

    for pattern in SECRET_PATTERNS:
        if re.search(pattern, content):
            print(
                "BLOCKED: Potential secret or API key detected in file content. "
                "Move sensitive values to environment variables or .env files.",
                file=sys.stderr,
            )
            sys.exit(2)  # exit code 2 = block the tool call

    sys.exit(0)


if __name__ == "__main__":
    main()
