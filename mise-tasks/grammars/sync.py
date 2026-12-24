#!/usr/bin/env python3
# MISE description="Apply the shared grammar files from templates/ to every grammar, or report drift with --check"
# USAGE flag "--check" help="Report differences and exit 1; write nothing"
# USAGE arg "[repos]" var=#true help="Grammar directories; default: every tree-sitter-* in repos.txt"
"""templates/grammar holds the shared files; templates/overrides/<repo> replaces a file for one repository."""

import os
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "templates" / "grammar"
OVERRIDES = ROOT / "templates" / "overrides"


def grammars() -> list[str]:
    lines = (ROOT / "repos.txt").read_text().splitlines()
    return [line.split()[0] for line in lines if line.startswith("tree-sitter-")]


def main() -> int:
    check = os.environ.get("usage_check") == "true" or "--check" in sys.argv[1:]
    repos = shlex.split(os.environ.get("usage_repos", "")) or [a for a in sys.argv[1:] if a != "--check"] or grammars()
    shared = sorted(p.relative_to(SHARED) for p in SHARED.rglob("*") if p.is_file())
    if not shared or not repos:
        print("nothing to compare: no template files or no grammars", file=sys.stderr)
        return 2
    drift = 0
    for repo in repos:
        if not (ROOT / repo).is_dir():
            print(f"{repo}: not cloned", file=sys.stderr)
            return 2
        for name in shared:
            override = OVERRIDES / repo / name
            source = override if override.is_file() else SHARED / name
            target = ROOT / repo / name
            if target.is_file() and target.read_bytes() == source.read_bytes():
                continue
            drift += 1
            print(f"{repo}: {name}")
            if not check:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
    print(f"{len(repos)} grammars, {len(shared)} shared files, {drift} {'differ' if check else 'written'}")
    return 1 if check and drift else 0


if __name__ == "__main__":
    sys.exit(main())
