#!/usr/bin/env python3
# MISE description="Apply the shared grammar files from templates/ to every grammar, or report drift with --check"
# USAGE flag "--check" help="Report differences and exit 1; write nothing"
# USAGE arg "[repos]" var=#true help="Grammar directories; default: every tree-sitter-* in repos.txt"
# MISE tools={python = "3.15.3"}
"""templates/grammar holds the shared files; templates/overrides/<repo> replaces a file for one repository.

bases.toml lists the files a grammar vendors from another repository; they are written with a provenance header.
"""

import os
import re
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "templates" / "grammar"
OVERRIDES = ROOT / "templates" / "overrides"
CACHE = ROOT / "reports" / "bases"
BASE_KEYS = {"repo", "source", "rev", "path", "into"}
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.txt")
# A phrase of each accepted license text, after whitespace is collapsed. ~keep
PERMISSIVE = {
    "MIT": "Permission is hereby granted, free of charge, to any person obtaining a copy",
    "Apache-2.0": "Apache License Version 2.0",
    "BSD": "Redistribution and use in source and binary forms",
    "ISC or 0BSD": "Permission to use, copy, modify, and/or distribute this software",
    "Unlicense": "This is free and unencumbered software released into the public domain",
    "CC0-1.0": "CC0 1.0 Universal",
}


def grammars() -> list[str]:
    lines = (ROOT / "repos.txt").read_text().splitlines()
    return [line.split()[0] for line in lines if line.startswith("tree-sitter-")]


def git(repo: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


def has_commit(repo: Path, rev: str) -> bool:
    command = ["git", "-C", str(repo), "cat-file", "-e", f"{rev}^{{commit}}"]
    return subprocess.run(command, check=False, capture_output=True).returncode == 0


def bases() -> list[dict[str, str]]:
    entries = tomllib.loads((ROOT / "bases.toml").read_text()).get("base", [])
    for entry in entries:
        if set(entry) != BASE_KEYS:
            raise ValueError(f"bases.toml: an entry needs exactly {sorted(BASE_KEYS)}, got {sorted(entry)}")
        if not re.fullmatch(r"[0-9a-f]{40}", entry["rev"]):
            raise ValueError(f"bases.toml: rev of {entry['repo']} is not a full commit SHA: {entry['rev']}")
        if entry["repo"] not in grammars():
            raise ValueError(f"bases.toml: {entry['repo']} is not a grammar in repos.txt")
        if Path(entry["into"]).is_absolute() or ".." in Path(entry["into"]).parts:
            raise ValueError(f"bases.toml: into leaves the repository: {entry['into']}")
    return entries


def source_url(source: str) -> str:
    return source if "://" in source else f"https://github.com/grammar-grove/{source}"


def source_repo(root: Path, source: str) -> tuple[Path, str]:
    """The local repository that holds a source, and the remote to fetch it from."""
    if "://" not in source:
        return root / source, "origin"
    repo = CACHE / f"{source.rstrip('/').removesuffix('.git').rsplit('/', 1)[-1]}.git"
    if not repo.is_dir():
        repo.mkdir(parents=True)
        git(repo, "init", "--quiet", "--bare")
    return repo, source


def license_of(repo: Path, rev: str) -> tuple[str, list[str]]:
    names = git(repo, "ls-tree", "--name-only", rev).decode().splitlines()
    name = next((n for n in LICENSE_NAMES if n in names), None)
    if name is None:
        raise ValueError(f"{repo.name}: no license file at {rev}")
    text = git(repo, "show", f"{rev}:{name}").decode()
    flat = " ".join(text.split())
    kind = next((kind for kind, phrase in PERMISSIVE.items() if phrase in flat), None)
    if kind is None:
        raise ValueError(f"{repo.name}: {name} at {rev} is not an accepted permissive license")
    lines = [line.strip() for line in text.splitlines()]
    return kind, [line for line in lines if re.match(r"Copyright\s+(\(c\)|©|\d{4})", line, re.IGNORECASE)]


def vendored(entry: dict[str, str]) -> bytes:
    """The content a base must have: the header, then the source file byte for byte."""
    repo, remote = source_repo(ROOT, entry["source"])
    rev, path = entry["rev"], entry["path"]
    if not has_commit(repo, rev):
        git(repo, "fetch", "--quiet", "--no-tags", remote, rev)
    kind, copyrights = license_of(repo, rev)
    # A line such as "Copyright ... (queries/tags.scm)" covers only the file it names. ~keep
    copyrights = [line for line in copyrights if not line.endswith(")") or line.endswith(f"({path})")]
    # CC0 dedicates the work to the public domain, so it names no holder whose line must be kept. ~keep
    dedicated = kind == "CC0-1.0" and not copyrights
    if not copyrights and not dedicated:
        raise ValueError(f"{entry['source']}: no copyright line covers {path}")
    child = (ROOT / entry["repo"] / "LICENSE").read_text()
    missing = [line for line in copyrights if line not in child]
    if missing:
        raise ValueError(f"{entry['repo']}/LICENSE lacks the lines of {entry['source']}: {'; '.join(missing)}")
    header = [
        f"Vendored from {source_url(entry['source'])} ({path})",
        f"at {rev} by grammar-grove's grammars:sync. Do not edit: change grammar.js.",
        *copyrights,
        f"{kind} public domain dedication." if dedicated else f"{kind} license, see ../LICENSE.",
    ]
    return "".join(f"// {line} ~keep\n" for line in header).encode() + b"\n" + git(repo, "show", f"{rev}:{path}")


def sync_bases(repos: list[str], check: bool) -> tuple[int, int, int]:
    """Write or compare the bases of repos; returns how many differ, how many were compared and how many exist."""
    entries = bases()
    if not entries:
        raise ValueError("nothing to compare: bases.toml has no entries")
    selected = [entry for entry in entries if entry["repo"] in repos]
    drift = 0
    for entry in selected:
        content = vendored(entry)
        target = ROOT / entry["repo"] / entry["into"]
        if target.is_file() and target.read_bytes() == content:
            continue
        drift += 1
        print(f"{entry['repo']}: {entry['into']}")
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
    return drift, len(selected), len(entries)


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
    try:
        written, selected, total = sync_bases(repos, check)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(getattr(error, "stderr", None) or error, file=sys.stderr)
        return 2
    drift += written
    print(
        f"{len(repos)} grammars, {len(shared)} shared files, {selected} of {total} bases,"
        f" {drift} {'differ' if check else 'written'}"
    )
    return 1 if check and drift else 0


if __name__ == "__main__":
    sys.exit(main())
