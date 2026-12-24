#!/usr/bin/env python3
# MISE description="List the upstream commits each grammar has not merged yet (fetches from upstream)"
# MISE tools={python = "3.15.3"}
import os
import pathlib
import subprocess
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "grammars"))
import sync

config = pathlib.Path(os.environ["MISE_CONFIG_ROOT"])


def git(repo: pathlib.Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


# Grammar clones live beside the main checkout, also when this runs from a worktree of the polyrepo.
root = pathlib.Path(git(config, "rev-parse", "--path-format=absolute", "--git-common-dir")).parent
failed = []
for name, entry in tomllib.loads((config / "upstreams.toml").read_text()).items():
    repo = root / name
    try:
        git(repo, "fetch", "--quiet", "--no-tags", entry["upstream"], entry["branch"])
        # A grammar extracted from a monorepo, or published with fresh history, shares no commits with its upstream.
        directory = entry.get("directory")
        unrelated = directory or entry.get("fresh")
        span = [f"{entry['synced']}..FETCH_HEAD"] if unrelated else ["HEAD..FETCH_HEAD"]
        if directory:
            span += ["--", directory]
        pending = git(repo, "log", "--oneline", *span)
    except (OSError, subprocess.CalledProcessError) as error:
        failed.append(name)
        sys.stderr.write(f"{name}: {getattr(error, 'stderr', error)}\n")
        continue
    count = len(pending.splitlines())
    sys.stdout.write(f"{name}: {count} upstream commit(s) not merged\n")
    for line in pending.splitlines():
        sys.stdout.write(f"    {line}\n")
# A base is behind when its source file changed on the default branch since the vendored commit. ~keep
for entry in sync.bases():
    name = f"{entry['repo']}/{entry['into']}"
    repo, remote = sync.source_repo(root, entry["source"])
    try:
        git(repo, "fetch", "--quiet", "--no-tags", remote, "HEAD")
        pending = git(repo, "log", "--oneline", f"{entry['rev']}..FETCH_HEAD", "--", entry["path"])
    except (OSError, subprocess.CalledProcessError) as error:
        failed.append(name)
        sys.stderr.write(f"{name}: {getattr(error, 'stderr', error)}\n")
        continue
    count = len(pending.splitlines())
    sys.stdout.write(f"{name}: base {entry['source']} has {count} newer commit(s) to {entry['path']}\n")
    for line in pending.splitlines():
        sys.stdout.write(f"    {line}\n")
sys.exit(1 if failed else 0)
