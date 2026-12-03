#!/usr/bin/env python3
"""Check the repository for real-looking personal data before it is published.

This repository is public, and a push to main is published at once. The rules are in
README.md, "Data in this repository", and mockups/README.md, "Data in a mockup". This
script checks the parts of them a script can check:

- email addresses: only the reserved example domains (example.org, example.edu,
  example.com, example.net, and anything ending in .example);
- IP addresses: only the documentation ranges 192.0.2.x, 198.51.100.x and 203.0.113.x;
- in mockups/internal/, paper IDs: a monthly number of 90000 or more, such as 2607.93842,
  and old-style IDs numbered 900 or more in their month, such as cond-mat/9704918;
- in mockups/, submission IDs: submit/9000000 or more;
- images: a new image anywhere, or any image in mockups/internal/, is listed for a person
  to look at, because a script cannot read one.

It cannot tell a real name from an invented one: names come from mockups/NAMES.md.

    python3 mockups/checks/check-data.py            every tracked file
    python3 mockups/checks/check-data.py --staged   what is staged (the git hook)
    python3 mockups/checks/check-data.py --pending  every change not yet committed,
                                                    staged or not, and new files
                                                    (the Claude Code hook)

It exits with an error if it finds anything. Fix what it finds. When the person committing
decides on purpose that a finding may stay, add a line for it to data-allow.txt, beside
this script, with the reason.
"""
import fnmatch
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ALLOW = Path(__file__).resolve().parent / "data-allow.txt"

IMAGE = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".heic", ".pdf")
SKIP = (".woff", ".woff2", ".ttf", ".otf", ".eot", ".ico", ".zip", ".gz", ".mp4", ".mov", ".svg")

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})")
SAFE_EMAIL = re.compile(r"(^|\.)example\.(org|edu|com|net)$|\.example$", re.I)
IP = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
SAFE_IP = ("192.0.2.", "198.51.100.", "203.0.113.", "127.", "0.0.0.0")
NEW_ID = re.compile(r"(?<![\d.])(\d{2})(0[1-9]|1[0-2])\.(\d{4,5})(?:v\d+)?(?![\d.])")
ARCHIVES = ("acc-phys|adap-org|alg-geom|ao-sci|astro-ph|atom-ph|bayes-an|chao-dyn|chem-ph|cmp-lg|comp-gas|"
            "cond-mat|cs|dg-ga|funct-an|gr-qc|hep-ex|hep-lat|hep-ph|hep-th|math|math-ph|mtrl-th|nlin|"
            "nucl-ex|nucl-th|patt-sol|physics|plasm-ph|q-alg|q-bio|quant-ph|solv-int|supr-con")
OLD_ID = re.compile(r"\b(?:" + ARCHIVES + r")(?:\.[A-Z]{2})?/(\d{2})(0[1-9]|1[0-2])(\d{3})\b")
SUBMIT = re.compile(r"\bsubmit/(\d+)\b")


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True).stdout


def files(mode):
    """Paths to check, and a reader for each path's content."""
    if mode == "--staged":
        out = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")
        paths = [p for p in out.split("\0") if p]
        return paths, set(paths), lambda p: subprocess.run(
            ["git", "show", ":" + p], cwd=REPO, capture_output=True, check=True).stdout
    if mode == "--pending":
        changed = git("diff", "HEAD", "--name-only", "--diff-filter=ACMR", "-z")
        new = git("ls-files", "--others", "--exclude-standard", "-z")
        paths = sorted({p for p in (changed + "\0" + new).split("\0") if p and (REPO / p).is_file()})
        return paths, set(paths), lambda p: (REPO / p).read_bytes()
    paths = [p for p in git("ls-files", "-z").split("\0") if p and (REPO / p).is_file()]
    return paths, set(), lambda p: (REPO / p).read_bytes()


def allowed():
    """Lines of data-allow.txt: path pattern | value or * | reason."""
    rules = []
    if ALLOW.exists():
        for n, line in enumerate(ALLOW.read_text().splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [x.strip() for x in line.split("|")]
            if len(parts) != 3 or not all(parts):
                sys.exit(f"{ALLOW.name}:{n}: write 'path pattern | value or * | reason'")
            rules.append(parts)
    return rules


def is_allowed(rules, path, value):
    return any(fnmatch.fnmatch(path, p) and (v == "*" or v == value) for p, v, _ in rules)


def check_text(path, text):
    found = []
    internal = path.startswith("mockups/internal/")
    in_mockups = path.startswith("mockups/")
    for n, line in enumerate(text.splitlines(), 1):
        for m in EMAIL.finditer(line):
            if not SAFE_EMAIL.search(m.group(1)):
                found.append((n, m.group(0), "email address off the reserved example domains"))
        for m in IP.finditer(line):
            parts = [int(x) for x in m.groups()]
            if max(parts) <= 255 and not m.group(0).startswith(SAFE_IP):
                found.append((n, m.group(0), "IP address outside the documentation ranges"))
        if internal:
            for m in NEW_ID.finditer(line):
                if len(m.group(3)) == 4:
                    found.append((n, m.group(0), "four-digit paper ID (2007 to 2014), which no number makes safe: "
                                                 "use a five-digit one of 90000 or more, such as 2607.93842"))
                elif int(m.group(3)) < 90000:
                    found.append((n, m.group(0), "paper ID that could be real: use a monthly number of 90000 or more"))
            for m in OLD_ID.finditer(line):
                if int(m.group(3)) < 900:
                    found.append((n, m.group(0), "old-style paper ID that could be real: use a number of 900 or more"))
        if in_mockups:
            for m in SUBMIT.finditer(line):
                if int(m.group(1)) < 9000000:
                    found.append((n, m.group(0), "submission ID that could be real: use 9000000 or more"))
    return found


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--all"
    if mode not in ("--all", "--staged", "--pending"):
        sys.exit(__doc__)
    paths, new, read = files(mode)
    rules = allowed()
    problems = []
    for path in paths:
        low = path.lower()
        if low.endswith(IMAGE):
            if (path in new or path.startswith("mockups/internal/")) and not is_allowed(rules, path, "*"):
                problems.append(f"{path}: image: look at it for real names, emails, IDs or anything an "
                                f"internal tool shows; if it holds none, add it to {ALLOW.name}")
            continue
        if low.endswith(SKIP):
            continue
        data = read(path)
        if b"\0" in data[:8000]:
            continue
        for n, value, why in check_text(path, data.decode("utf-8", "replace")):
            if not is_allowed(rules, path, value):
                problems.append(f"{path}:{n}: {value}: {why}")
    if problems:
        print("Data check: possible real data, which this public repository must not publish.\n")
        print("\n".join(problems))
        print(f"\nReplace each with invented data (mockups/NAMES.md lists safe names and values). "
              f"If the person committing decides on purpose that one may stay, add a line to "
              f"mockups/checks/{ALLOW.name}: path pattern | value or * | reason.")
        sys.exit(1)
    print(f"Data check: {len(paths)} files, nothing found.")


if __name__ == "__main__":
    main()
