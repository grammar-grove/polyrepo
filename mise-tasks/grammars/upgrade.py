#!/usr/bin/env python3
# MISE description="Move every grammar to a tree-sitter CLI version and parser ABI, regenerate, bump and test"
# USAGE arg "<cli>" help="tree-sitter CLI version, e.g. 0.27.3"
# USAGE arg "<abi>" help="Parser ABI, e.g. 15"
# USAGE flag "--mise <version>" help="mise version CI installs, used to write mise.lock" default="2026.10.24"
"""Edits the templates, syncs them, then regenerates, bumps the patch version and tests each grammar.

It commits nothing: review each diff, commit and push per repository.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT / "templates"


def run(cwd: Path, *command: str) -> bool:
    return subprocess.run(command, cwd=cwd, check=False).returncode == 0


def retarget(cli: str, abi: str) -> list[Path]:
    """Point every template mise.toml at the new CLI and ABI."""
    changed = sorted(TEMPLATES.rglob("mise.toml"))
    for path in changed:
        text, tools = re.subn(r'(?m)^tree-sitter = ".*"$', f'tree-sitter = "{cli}"', path.read_text())
        text, flags = re.subn(r"--abi \d+", f"--abi {abi}", text)
        if not tools or not flags:
            sys.exit(f"{path}: no tree-sitter pin or --abi flag to replace")
        path.write_text(text)
    return changed


def bump(manifest: Path) -> str:
    data = json.loads(manifest.read_text())
    major, minor, patch = (int(part) for part in data["metadata"]["version"].split("."))
    version = f"{major}.{minor}.{patch + 1}"
    text, count = re.subn(r'("version":\s*)"[\d.]+"', rf'\g<1>"{version}"', manifest.read_text(), count=1)
    if not count:
        sys.exit(f"{manifest}: no version to bump")
    manifest.write_text(text)
    return version


def main() -> int:
    cli, abi, mise = os.environ["usage_cli"], os.environ["usage_abi"], os.environ["usage_mise"]
    repos = [
        line.split()[0] for line in (ROOT / "repos.txt").read_text().splitlines() if line.startswith("tree-sitter-")
    ]
    dirty = [r for r in repos if subprocess.check_output(["git", "-C", ROOT / r, "status", "--porcelain"])]
    if dirty:
        sys.exit(f"commit or discard local changes first: {', '.join(dirty)}")
    ci_mise = ["mise", "x", f"github:jdx/mise@{mise}", "--", "mise"]
    # The older binary does not see the trust the newer one recorded.
    os.environ["MISE_TRUSTED_CONFIG_PATHS"] = str(ROOT)
    for path in retarget(cli, abi):
        folder = path.parent
        if not (folder / "mise.lock").is_file():
            continue  # this override shares the template lock file
        if not run(folder, *ci_mise, "lock"):
            sys.exit(f"{folder}: could not write mise.lock")
    # An override without its own lock file uses the shared one.
    if not run(ROOT, "mise", "run", "grammars:sync"):
        sys.exit("sync failed")
    failed = []
    for repo in repos:
        folder = ROOT / repo
        version = bump(folder / "tree-sitter.json")
        ok = all(
            run(folder, "mise", *step) for step in (["trust", "-q"], ["install"], ["run", "test"], ["run", "lint"])
        )
        print(f"{repo}: {version} {'ok' if ok else 'FAILED'}")
        if not ok:
            failed.append(repo)
    print(f"{len(repos)} grammars, {len(failed)} failed: {' '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
