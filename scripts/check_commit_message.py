"""Validate Conventional Commit messages."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

PATTERN = re.compile(
    r"^(build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test)"
    r"(\([a-z0-9._-]+\))?(!)?: .{1,120}$"
)


def _message_from_git() -> str:
    return subprocess.check_output(
        ["git", "log", "-1", "--pretty=%s"], text=True, stderr=subprocess.DEVNULL
    ).strip()


def _message_from_commit_msg_file(path: str) -> str:
    return Path(path).read_text(encoding="utf-8").splitlines()[0].strip()


def main() -> int:
    if len(sys.argv) > 1:
        candidate = Path(sys.argv[1])
        message = _message_from_commit_msg_file(sys.argv[1]) if candidate.exists() else sys.argv[1]
    else:
        message = _message_from_git()

    if PATTERN.match(message):
        return 0

    print(
        "Commit message must follow Conventional Commits, for example: "
        "feat(parser): add PDF extraction guard"
    )
    print(f"Received: {message}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

