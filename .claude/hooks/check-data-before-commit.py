#!/usr/bin/env python3
"""Claude Code hook: before a Bash command that commits, check for real-looking personal data.

Runs mockups/checks/check-data.py --pending (every change not yet committed, staged or not,
and new files, so `git add -A && git commit` is covered) and denies the command if it finds
anything, with the findings as the reason. When the git hook is turned on
(core.hooksPath = .githooks) it checks the commit itself, so this hook steps aside, unless
the command skips git hooks with --no-verify.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

payload = json.load(sys.stdin)
command = (payload.get("tool_input") or {}).get("command") or ""
if not re.search(r"\bgit\b[^;&|\n]*\bcommit\b", command):
    sys.exit(0)

hooks_path = subprocess.run(["git", "config", "core.hooksPath"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
if hooks_path == ".githooks" and "--no-verify" not in command and not re.search(r"\s-n\b", command):
    sys.exit(0)

check = subprocess.run([sys.executable, str(ROOT / "mockups/checks/check-data.py"), "--pending"],
                       cwd=ROOT, capture_output=True, text=True)
if check.returncode != 0:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (check.stdout + check.stderr).strip(),
    }}))
