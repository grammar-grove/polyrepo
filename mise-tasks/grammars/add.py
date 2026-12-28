#!/usr/bin/env python3
# MISE description="Fork a permissively licensed grammar into the org, verify it, and register it"
# USAGE arg "<upstream>" help="Upstream repository: owner/repo or a GitHub, GitLab or Codeberg URL"
# USAGE flag "--apply" help="Write the local repository, publish it and register it; without it only print the plan"
# USAGE flag "--name <name>" help="Repository name (default: upstream repo name, must start with tree-sitter-)"
# USAGE flag "--branch <branch>" help="Upstream branch to take (default: upstream default branch)"
# USAGE flag "--directory <path>" help="Subdirectory that holds the grammar in a monorepo"
# USAGE flag "--fresh" help="Import the kept files as one commit instead of carrying upstream history"
# USAGE flag "--title <title>" help="Language display name (default: grammar title in tree-sitter.json)"
# USAGE flag "--license <spdx>" help="Accepted upstream SPDX license when LICENSE detection is ambiguous"
# USAGE flag "--accept-license-audit" help="Proceed after reviewing license/provenance findings printed by the audit"
# USAGE flag "--local-only" help="Prepare and commit the local repository only; do not publish or register"
# USAGE flag "--skip-checks" help="Skip mise install/format/test/lint/verify in the grammar repository"
# USAGE flag "--skip-register" help="Do not edit the polyrepo registration files"
# USAGE flag "--push-polyrepo" help="Push the polyrepo and dot-github registration commits"
# USAGE flag "--drop <paths>" help="Comma-separated paths to remove from the imported grammar (e.g. foreign queries)"
# USAGE flag "--resume" help="Continue a prepared local repository after fixing failures"
# USAGE flag "--defer-commit" help="Update polyrepo registration files without committing them (for batches)"
# MISE tools={python = "3.15.3"}
"""Create a Grammar Grove grammar repository from an upstream and register it.

The mechanical steps follow the add-grammar skill: clone or copy the upstream, keep only grammar
files, write the org license/README/tree-sitter.json and shared templates, commit, run the grammar
checks, create the org GitHub repository, configure it, and register it in the polyrepo.

Upstream pull request merges are intentionally left for review: the plan prints the open ones.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.parse
from pathlib import Path

import sync as grammar_sync

ROOT = Path(__file__).resolve().parents[2]
ORG = "grammar-grove"
YEAR = "2026"
TEMPLATES = ROOT / "templates" / "grammar"
OVERRIDES = ROOT / "templates" / "overrides"
ACCEPTED = {
    "MIT",
    "MIT-0",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
    "0BSD",
    "Unlicense",
    "CC0-1.0",
}
MIT_BODY = (
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    'of this software and associated documentation files (the "Software"), to deal\n'
    "in the Software without restriction, including without limitation the rights\n"
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n"
    "copies of the Software, and to permit persons to whom the Software is\n"
    "furnished to do so, subject to the following conditions:\n\n"
    "The above copyright notice and this permission notice shall be included in all\n"
    "copies or substantial portions of the Software.\n\n"
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n'
    "IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\n"
    "FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\n"
    "AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n"
    "LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\n"
    "OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\n"
    "SOFTWARE.\n"
)
OUR_COPYRIGHT = f"Copyright (c) {YEAR} Grammar Grove contributors"
LICENSE_FILE_RE = re.compile(r"^(?:LICEN[CS]E|COPYING|UNLICENSE|NOTICE)", re.IGNORECASE)
CORE_FILES = {"grammar.js", "grammar.json", "tree-sitter.json", "README.md"}
CORE_DIRS = {"grammar", "src", "queries", "test", "common"}
LABELS = {
    "bug": ("d73a4a", "Wrong parse or highlight"),
    "grammar-request": ("0e8a16", "New syntax or grammar"),
    "upstream-sync": ("1d76db", "Changes to merge from upstream"),
}
AUDIT_PATTERNS = [
    (re.compile(r"\b(?:A?GPL|LGPL)[- ]?\d", re.I), "copyleft license"),
    (re.compile(r"\bMPL-?2\.0\b|Mozilla Public License", re.I), "MPL"),
    (re.compile(r"\bArtistic-?[12]", re.I), "Artistic license"),
    (re.compile(r"CC[ -]BY[ -]SA|Creative Commons Attribution-ShareAlike", re.I), "CC BY-SA"),
    (
        re.compile(r"Stack\s*Overflow|CodeReview\.StackExchange|stackoverflow\.com", re.I),
        "StackOverflow/CodeReview snippet",
    ),
    (re.compile(r"SPDX-License-Identifier:\s*([^\s*]+)", re.I), "SPDX header"),
    (re.compile(r"\b(?:copied|adapted|ported|derived)\s+from\b", re.I), "provenance note"),
]


def flag(name: str) -> bool:
    return os.environ.get(f"usage_{name}") == "true" or f"--{name}" in sys.argv[1:]


def option(name: str, default: str | None = None) -> str | None:
    env = os.environ.get(f"usage_{name}")
    if env:
        return env
    argv = sys.argv[1:]
    if f"--{name}" in argv:
        index = argv.index(f"--{name}")
        if index + 1 < len(argv):
            return argv[index + 1]
    return default


def positional() -> str:
    env = os.environ.get("usage_upstream")
    if env:
        return env
    for arg in sys.argv[1:]:
        if not arg.startswith("-"):
            prev = sys.argv[sys.argv.index(arg) - 1] if sys.argv.index(arg) else ""
            if not prev.startswith("--") or "=" in prev:
                return arg
    sys.exit("missing <upstream>")


def run(
    command: list[str], cwd: Path | None = None, check: bool = True, capture: bool = False, env: dict | None = None
):
    full_env = os.environ.copy()
    full_env.setdefault("MISE_TRUSTED_CONFIG_PATHS", str(ROOT))
    if env:
        full_env.update(env)
    result = subprocess.run(command, cwd=cwd, check=False, text=True, capture_output=capture, env=full_env)
    if check and result.returncode != 0:
        output = (result.stderr or result.stdout or "").strip()
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(command)}\n{output}")
    return result


def git(repo: Path, *args: str, capture: bool = True) -> str:
    return run(["git", "-C", str(repo), *args], capture=capture).stdout.strip()


def parse_upstream(value: str) -> dict:
    value = value.strip()
    ssh = re.fullmatch(r"git@([^:]+):(.+)", value)
    if ssh:
        host, path = ssh.group(1), ssh.group(2)
    else:
        if "://" not in value:
            value = "https://github.com/" + value
        parsed = urllib.parse.urlparse(value)
        host, path = parsed.netloc.lower(), parsed.path
    parts = [part for part in path.strip("/").split("/") if part]
    if len(parts) < 2:
        sys.exit(f"not a repository URL: {value}")
    if parts[-1].endswith(".git"):
        parts[-1] = parts[-1][:-4]
    owner, repo = parts[0], parts[1]
    if host.startswith("www."):
        host = host[4:]
    web_url = f"https://{host}/{owner}/{repo}"
    return {"host": host, "owner": owner, "repo": repo, "web_url": web_url, "clone_url": web_url + ".git"}


def default_name(upstream: dict) -> str:
    name = upstream["repo"]
    if not name.startswith("tree-sitter-"):
        sys.exit(f"upstream repo {name} does not start with tree-sitter-; pass --name tree-sitter-<language>")
    return name


def detect_license(text: str) -> str | None:
    flat = " ".join(text.split())
    lower = flat.lower()
    if "apache license" in lower and "version 2.0" in lower:
        return "Apache-2.0"
    if "gnu general public license" in lower or "gnu lesser general public license" in lower:
        return None
    if "mozilla public license" in lower:
        return None
    if "cc0 1.0 universal" in lower:
        return "CC0-1.0"
    if "this is free and unencumbered software released into the public domain" in lower:
        return "Unlicense"
    if "mit no attribution" in lower:
        return "MIT-0"
    if "redistribution and use in source and binary forms" in lower:
        return "BSD-3-Clause" if "neither the name" in lower else "BSD-2-Clause"
    if "permission to use, copy, modify, and/or distribute this software" in lower:
        return "ISC" if ("shall be included" in lower or "appear in all copies" in lower) else "0BSD"
    if "permission is hereby granted, free of charge" in lower:
        return "MIT"
    return None


def license_files(repo: Path) -> list[Path]:
    return sorted(
        path
        for path in repo.iterdir()
        if path.is_file() and LICENSE_FILE_RE.match(path.name) and "notice" not in path.name.lower()
    )


def read_licenses(repo: Path, override: str | None) -> list[tuple[str, Path, str]]:
    found = []
    for path in license_files(repo):
        text = path.read_text(errors="ignore")
        spdx = detect_license(text)
        if spdx:
            found.append((spdx, path, text))
        elif path.name.lower() not in {"license-license", "notice"}:
            sys.exit(f"{path.name}: license text not recognized; handle this fork manually")
    if not found:
        if override and override in ACCEPTED:
            primary = next((p for p in license_files(repo)), None)
            if primary is None:
                sys.exit("no LICENSE file found; cannot fork without a license file")
            return [(override, primary, primary.read_text(errors="ignore"))]
        sys.exit("no accepted LICENSE file detected; review or pass --license <spdx>")
    licenses = [(override if override and len(found) == 1 else spdx, path, text) for spdx, path, text in found]
    for spdx, path, _ in licenses:
        if spdx not in ACCEPTED:
            sys.exit(f"{path.name}: license {spdx} is not accepted")
    return licenses


def mit_license_text() -> str:
    return f"MIT License\n\n{OUR_COPYRIGHT}\n\n{MIT_BODY}"


def rewrite_mit_text(text: str) -> str:
    if "Grammar Grove contributors" in text:
        return text if text.endswith("\n") else text + "\n"
    lines = text.splitlines()
    body = next(
        (i for i, line in enumerate(lines) if line.strip().lower().startswith("permission is hereby granted")), None
    )
    if body is None:
        return mit_license_text()
    insert_at = body
    while insert_at > 0 and not lines[insert_at - 1].strip():
        insert_at -= 1
    lines.insert(insert_at, OUR_COPYRIGHT)
    return "\n".join(lines) + "\n"


def apply_license(repo: Path, opts: dict) -> dict:
    licenses = read_licenses(repo, opts["license"])
    spdxes = sorted({spdx for spdx, _, _ in licenses})
    public_domain = {"0BSD", "Unlicense", "CC0-1.0"}
    if set(spdxes) <= public_domain:
        for _, path, _ in licenses:
            path.unlink()
        (repo / "LICENSE").write_text(mit_license_text())
        return {"upstream": " OR ".join(spdxes), "metadata": "MIT", "spdxes": spdxes}
    mit = next(((path, text) for spdx, path, text in licenses if spdx == "MIT"), None)
    for spdx, path, text in licenses:
        if spdx == "MIT" or spdx in public_domain:
            continue
        target_license = repo / f"LICENSE-{spdx}"
        if path != target_license:
            path.unlink()
        target_license.write_text(text if text.endswith("\n") else text + "\n")
    if mit:
        path, text = mit
        target = repo / "LICENSE"
        if path != target:
            path.unlink()
        target.write_text(rewrite_mit_text(text))
    else:
        (repo / "LICENSE").write_text(mit_license_text())
    metadata_license = "MIT" if spdxes == ["MIT"] else " AND ".join(sorted(set(spdxes) | {"MIT"}))
    return {"upstream": " AND ".join(spdxes), "metadata": metadata_license, "spdxes": spdxes}


def package_metadata(repo: Path) -> dict:
    package = repo / "package.json"
    if not package.is_file():
        return {}
    try:
        return json.loads(package.read_text())
    except (OSError, json.JSONDecodeError):
        return {}


def grammar_paths(repo: Path) -> set[str]:
    keep: set[str] = set()
    manifest = repo / "tree-sitter.json"
    if manifest.is_file():
        try:
            for grammar in json.loads(manifest.read_text()).get("grammars", []):
                path = grammar.get("path", ".")
                if path and path != ".":
                    keep.add(Path(path).parts[0])
        except (OSError, json.JSONDecodeError):
            pass
    grammar_js = repo / "grammar.js"
    if grammar_js.is_file():
        text = grammar_js.read_text(errors="ignore")
        for match in re.finditer(r"""(?:require\(|from\s+)["'](\./[^"']+)["']""", text):
            raw = match.group(1)[2:]
            parts = Path(raw).parts
            if parts:
                keep.add(parts[0])
                candidate = repo / raw
                if candidate.is_file() and candidate.parent == repo:
                    keep.add(candidate.name)
                if candidate.with_suffix(".js").is_file():
                    keep.add(candidate.with_suffix(".js").name)
    return keep


def needs_package_json(repo: Path) -> bool:
    grammar_js = repo / "grammar.js"
    package = package_metadata(repo)
    if package.get("type") == "module":
        return True
    if grammar_js.is_file():
        text = grammar_js.read_text(errors="ignore")
        return bool(re.search(r"(?m)^\s*export\s+default\b", text))
    return False


def cleanup_tree(repo: Path) -> list[str]:
    extra = grammar_paths(repo)
    keep_package = needs_package_json(repo)
    removed = []
    if (repo / "corpus").is_dir() and not (repo / "test").exists():
        (repo / "test").mkdir()
        (repo / "corpus").rename(repo / "test" / "corpus")
        removed.append("corpus/ -> test/corpus/")
    for entry in sorted(repo.iterdir()):
        name = entry.name
        if name == ".git":
            continue
        keep = (
            name in CORE_FILES
            or name in CORE_DIRS
            or name in extra
            or LICENSE_FILE_RE.match(name) is not None
            or (name == "package.json" and keep_package)
        )
        if keep:
            continue
        removed.append(name + ("/" if entry.is_dir() else ""))
        if entry.is_dir():
            shutil.rmtree(entry)
        else:
            entry.unlink()
    if not (repo / "grammar.js").is_file() and not (repo / "grammar.json").is_file():
        sys.exit("upstream has no grammar.js at the repository root (use --directory for a monorepo)")
    return removed


def camel_case(name: str) -> str:
    return "".join(part.capitalize() for part in re.split(r"[^A-Za-z0-9]+", name) if part)


def build_manifest(repo: Path, title: str | None, description: str) -> dict:
    manifest_path = repo / "tree-sitter.json"
    package = package_metadata(repo)
    if manifest_path.is_file():
        manifest = json.loads(manifest_path.read_text())
    else:
        language = repo.name.removeprefix("tree-sitter-")
        entries = package.get("tree-sitter") or []
        if isinstance(entries, dict):
            entries = [entries]
        grammars = []
        for entry in entries:
            scope = entry.get("scope") or f"source.{language}"
            name = entry.get("name") or scope.split(".")[-1]
            grammar = {
                "name": name,
                "camelcase": entry.get("camelcase") or camel_case(title or name),
                "title": entry.get("title") or title or camel_case(name),
                "scope": scope,
                "path": entry.get("path", "."),
            }
            for key in (
                "file-types",
                "highlights",
                "injections",
                "locals",
                "folds",
                "indents",
                "injection-regex",
                "class-name",
            ):
                if key in entry:
                    grammar[key] = entry[key]
            grammar.setdefault("class-name", "TreeSitter" + camel_case(title or name))
            if "file-types" not in grammar:
                grammar["file-types"] = [name]
            grammars.append(grammar)
        if not grammars:
            grammars = [
                {
                    "name": language,
                    "camelcase": camel_case(title or language),
                    "title": title or camel_case(language),
                    "scope": f"source.{language}",
                    "path": ".",
                    "file-types": [language],
                    "injection-regex": f"^{language}$",
                    "class-name": "TreeSitter" + camel_case(title or language),
                }
            ]
        manifest = {
            "$schema": "https://tree-sitter.github.io/tree-sitter/assets/schemas/config.schema.json",
            "grammars": grammars,
        }
    manifest.pop("bindings", None)
    grammars = manifest.setdefault("grammars", [])
    if not grammars:
        sys.exit("tree-sitter.json has no grammars")
    if title:
        grammars[0]["title"] = title
    for grammar in grammars:
        for key in ("highlights", "injections", "locals", "folds", "indents", "tags"):
            if key not in grammar:
                continue
            value = grammar[key]
            values = value if isinstance(value, list) else [value]
            kept = [item for item in values if not str(item).startswith("node_modules/")]
            if not kept:
                grammar.pop(key)
            else:
                grammar[key] = kept if isinstance(value, list) else kept[0]
    existing_metadata = manifest.get("metadata", {})
    metadata = dict(existing_metadata)
    metadata["version"] = "0.1.0"
    metadata["license"] = None  # filled by caller
    metadata.setdefault(
        "description",
        description or f"{title or grammars[0].get('title') or grammars[0]['name']} grammar for tree-sitter",
    )
    metadata.setdefault("authors", [{"name": "Grammar Grove contributors"}])
    links = dict(metadata.get("links", {}))
    links["repository"] = f"https://github.com/{ORG}/{repo.name}"
    metadata["links"] = links
    metadata.pop("license")
    ordered = {
        "version": metadata["version"],
        "license": None,
        "description": metadata["description"],
        "authors": metadata["authors"],
    }
    for key, value in metadata.items():
        if key not in ordered:
            ordered[key] = value
    links_value = ordered.pop("links")
    ordered["links"] = links_value
    manifest["metadata"] = ordered
    return manifest


def write_readme(repo: Path, upstream: dict, opts: dict, license_info: dict, manifest: dict) -> None:
    grammars = manifest["grammars"]
    title = opts["title"] or grammars[0].get("title") or camel_case(repo.name.removeprefix("tree-sitter-"))
    origin_parts = []
    if opts["fresh"]:
        origin_parts.append(
            f"The grammar starts from the source files of [{upstream['owner']}/{upstream['repo']}]({upstream['web_url']}) "
            f"at commit `{opts['upstream_sha']}`. Upstream history was not carried over."
        )
    else:
        parent_text = ""
        if upstream["host"] == "github.com":
            info = gh_json([f"repos/{upstream['owner']}/{upstream['repo']}"])
            parent = (info or {}).get("parent") or {}
            if parent.get("full_name"):
                parent_text = f", itself a fork of [{parent['full_name']}]({parent.get('html_url', '')})"
        if upstream["host"] == "github.com" and not parent_text:
            origin_parts.append(
                f"Forked from [{upstream['owner']}/{upstream['repo']}]({upstream['web_url']}) and detached from its fork network."
            )
        else:
            origin_parts.append(
                f"Forked from [{upstream['owner']}/{upstream['repo']}]({upstream['web_url']}){parent_text} and detached from its fork network."
                if parent_text
                else f"Forked from [{upstream['owner']}/{upstream['repo']}]({upstream['web_url']})."
            )
    if opts["directory"]:
        origin_parts.append(f"It is extracted from the `{opts['directory']}` directory.")
    origin_parts.append(
        "Upstream changes are applied by hand, never merged; the [polyrepo](https://github.com/grammar-grove/polyrepo) records the last synced commit."
        if opts["fresh"]
        else "Upstream changes are merged in by hand; the [polyrepo](https://github.com/grammar-grove/polyrepo) records the last synced commit."
    )
    spdxes = license_info.get("spdxes") or [license_info["upstream"]]
    if spdxes == ["MIT"]:
        license_text = "[MIT](LICENSE), with the upstream copyright retained."
    elif set(spdxes) <= {"0BSD", "Unlicense", "CC0-1.0"}:
        license_text = f"[MIT](LICENSE). The upstream grammar is published under {' and '.join(spdxes)}."
    elif spdxes == ["MIT"] or (len(spdxes) > 1 and "MIT" in spdxes):
        parts = []
        for spdx in spdxes:
            if spdx == "MIT":
                parts.append("[MIT](LICENSE)")
            elif spdx in {"0BSD", "Unlicense", "CC0-1.0"}:
                parts.append(spdx)
            else:
                parts.append(f"[{spdx}](LICENSE-{spdx})")
        license_text = f"Upstream's grammar is under {' and '.join(parts)}, with upstream copyright lines retained; Grammar Grove's changes are under the [MIT License](LICENSE)."
    else:
        parts = [f"[{spdx}](LICENSE-{spdx})" for spdx in spdxes]
        license_text = (
            f"[MIT](LICENSE) for Grammar Grove's changes; the upstream grammar is under {' and '.join(parts)}."
        )
    text = f"""# {repo.name}

[![CI](https://github.com/{ORG}/{repo.name}/actions/workflows/ci.yml/badge.svg)](https://github.com/{ORG}/{repo.name}/actions/workflows/ci.yml)

A [Tree-sitter](https://tree-sitter.github.io/tree-sitter/) grammar for {title}, maintained by AI agents in
[Grammar Grove](https://github.com/grammar-grove).

## Origin

{" ".join(origin_parts)}

## Use

This grammar is consumed by [tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack), which
pins it by commit. Versions are GitHub tags and releases; it is not published to any package registry. To release, raise
`metadata.version` in `tree-sitter.json`: CI tags it once the checks pass on `main`.

## Develop

Install [mise](https://mise.jdx.dev) and a C compiler, then:

```sh
mise install
mise run test     # generate the parser and run the tests
mise run verify   # the extra checks CI runs
mise run lint
mise run format
```

Change `grammar.js` and add a case under `test/corpus/` for every fix. Never rewrite published history: downstream
pins commits by SHA.

## License

{license_text}
"""
    (repo / "README.md").write_text(text)


def copy_templates(repo: Path) -> list[str]:
    written = []
    for source in sorted(path for path in TEMPLATES.rglob("*") if path.is_file()):
        rel = source.relative_to(TEMPLATES)
        override = OVERRIDES / repo.name / rel
        chosen = override if override.is_file() else source
        target = repo / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(chosen, target)
        shutil.copymode(chosen, target)
        written.append(str(rel))
    return written


def drop_paths(repo: Path, spec: str | None) -> list[str]:
    removed = []
    for item in [part.strip() for part in (spec or "").split(",") if part.strip()]:
        target = repo / item
        if not target.exists():
            sys.exit(f"--drop path does not exist: {item}")
        if target.is_dir():
            shutil.rmtree(target)
            removed.append(item + "/")
        else:
            target.unlink()
            removed.append(item)
    return removed


def add_copyright_lines(repo: Path, lines: list[str]) -> None:
    license_path = repo / "LICENSE"
    if not license_path.is_file():
        return
    text = license_path.read_text()
    own_lines = [line for line in lines if line and line not in text]
    if not own_lines:
        return
    file_lines = text.splitlines()
    body = next(
        (i for i, line in enumerate(file_lines) if line.strip().lower().startswith("permission is hereby granted")),
        len(file_lines),
    )
    insert_at = body
    while insert_at > 0 and not file_lines[insert_at - 1].strip():
        insert_at -= 1
    for index, line in enumerate(own_lines):
        file_lines.insert(insert_at + index, line)
    license_path.write_text("\n".join(file_lines) + "\n")


def vendored_bytes(repo: Path, entry: dict) -> bytes:
    source_repo, remote = grammar_sync.source_repo(ROOT, entry["source"])
    rev = entry["rev"]
    if not grammar_sync.has_commit(source_repo, rev):
        grammar_sync.git(source_repo, "fetch", "--quiet", "--no-tags", remote, rev)
    kind, copyrights = grammar_sync.license_of(source_repo, rev)
    copyrights = [line for line in copyrights if not line.endswith(")") or line.endswith(f"({entry['path']})")]
    lines = [
        f"Vendored from {grammar_sync.source_url(entry['source'])} ({entry['path']})",
        f"at {rev} by grammar-grove's grammars:sync. Do not edit: change grammar.js.",
        *copyrights,
        f"{kind} public domain dedication."
        if kind == "CC0-1.0" and not copyrights
        else f"{kind} license, see ../LICENSE.",
    ]
    header = "".join(f"// {line} ~keep\n" for line in lines) + "\n"
    body = grammar_sync.git(source_repo, "show", f"{rev}:{entry['path']}")
    return header.encode() + body


def vendor_bases(repo: Path, dry_run: bool) -> list[dict]:
    grammar_js = repo / "grammar.js"
    text = grammar_js.read_text(errors="ignore")
    pattern = re.compile(r"""require\(\s*["']tree-sitter-([A-Za-z0-9_.-]+)/grammar(?:\.js)?["']\s*\)""")
    deps = sorted(set(pattern.findall(text)))
    if not deps:
        return []
    entries: list[dict] = []
    seen: set[str] = set()
    esm: dict[str, bool] = {}

    def add_dependency(dep: str) -> None:
        if dep in seen:
            return
        seen.add(dep)
        source_dir = ROOT / f"tree-sitter-{dep}"
        if not (source_dir / ".git").exists():
            sys.exit(f"grammar.js requires tree-sitter-{dep}/grammar but {source_dir} is not cloned in the polyrepo")
        source_root = source_dir / "grammar.js"
        root_text = source_root.read_text(errors="ignore")
        reexport = re.search(
            r'export\s*\{\s*default\s*\}\s*from\s*["\']\./grammar/([A-Za-z0-9_.-]+)\.js["\']', root_text
        )
        path = (
            f"grammar/{reexport.group(1)}.js"
            if reexport and (source_dir / "grammar" / f"{reexport.group(1)}.js").is_file()
            else "grammar.js"
        )
        source_file = source_dir / path
        source_text = source_file.read_text(errors="ignore")
        esm[dep] = bool(re.search(r"(?m)^\s*export\s+default\b", source_text))
        rev = git(source_dir, "rev-parse", "HEAD")
        into = f"grammar/{dep}.js"
        entry = {"repo": repo.name, "source": f"tree-sitter-{dep}", "rev": rev, "path": path, "into": into}
        if not any(e["into"] == into for e in entries):
            _kind, copyrights = grammar_sync.license_of(source_dir, rev)
            add_copyright_lines(repo, copyrights)
            entries.append(entry)
            if not dry_run:
                target = repo / into
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(vendored_bytes(repo, entry))
        for match in re.finditer(r"""(?:from\s+|require\(\s*)["']\./([A-Za-z0-9_.-]+?)(?:\.js)?["']""", source_text):
            child = match.group(1)
            if (ROOT / f"tree-sitter-{child}").is_dir():
                add_dependency(child)

    for dep in deps:
        add_dependency(dep)
    for dep in deps:
        suffix = ".default" if esm.get(dep) else ""
        text = re.sub(
            rf"""require\(\s*["']tree-sitter-{re.escape(dep)}/grammar(?:\.js)?["']\s*\)""",
            f'require("./grammar/{dep}"){suffix}',
            text,
        )
    grammar_js.write_text(text)
    return entries


def audit_license(repo: Path) -> list[str]:
    findings = []
    text_suffixes = {".js", ".c", ".h", ".cc", ".cpp", ".py", ".scm", ".json", ".jsonc", ".txt", ".md"}
    for path in sorted(repo.rglob("*")):
        if (
            not path.is_file()
            or ".git" in path.parts
            or path.name.lower().startswith(("license", "copying", "unlicense", "notice"))
        ):
            continue
        if path.suffix.lower() not in text_suffixes:
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        for pattern, label in AUDIT_PATTERNS:
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append(f"{path.relative_to(repo)}:{line}: {label}: {match.group(0).strip()[:80]}")
    return findings


def gh_api(
    args: list[str], *, method: str | None = None, fields: list[tuple[str, str]] | None = None, check: bool = True
):
    command = ["gh", "api", *args]
    if method:
        command[2:2] = ["-X", method]
    for kind, field in fields or []:
        command.extend([f"-{kind}", field])
    result = run(command, check=False, capture=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"gh api failed: {' '.join(command)}\n{result.stderr.strip()}")
    return result


def gh_json(args: list[str]):
    result = gh_api(args, check=False)
    if result.returncode != 0:
        return None
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return None


def git_clone(requested: dict, target: Path, branch: str | None) -> tuple[str, str]:
    command = ["git", "clone", "--quiet"]
    if branch:
        command += ["--branch", branch]
    command += [requested["clone_url"], str(target)]
    run(command)
    actual_branch = git(target, "symbolic-ref", "--short", "HEAD")
    sha = git(target, "rev-parse", "HEAD")
    return actual_branch, sha


def prepare_repository(target: Path, upstream: dict, opts: dict, dry_run: bool) -> dict:
    created_temp = None
    try:
        if opts["fresh"]:
            temp = Path(
                tempfile.mkdtemp(prefix="gg-add-", dir=ROOT / "reports" if (ROOT / "reports").exists() else None)
            )
            created_temp = temp
            temp_clone = temp / "upstream"
            branch, sha = git_clone(upstream, temp_clone, opts["branch"])
            source_root = temp_clone / opts["directory"] if opts["directory"] else temp_clone
            if not source_root.is_dir():
                raise RuntimeError(f"directory {opts['directory']} does not exist upstream")
            target.mkdir(parents=True, exist_ok=False)
            run(["git", "init", "--quiet", "-b", "main", str(target)])
            for entry in source_root.iterdir():
                if entry.name == ".git":
                    continue
                dest = target / entry.name
                if entry.is_dir():
                    shutil.copytree(entry, dest, symlinks=True)
                else:
                    shutil.copy2(entry, dest)
            run(["git", "-C", str(target), "remote", "add", "upstream", upstream["clone_url"]])
        else:
            branch, sha = git_clone(upstream, target, opts["branch"])
            run(["git", "-C", str(target), "remote", "rename", "origin", "upstream"])
            if opts["directory"]:
                if not (target / opts["directory"]).is_dir():
                    raise RuntimeError(f"directory {opts['directory']} does not exist upstream")
                run(
                    [
                        "git",
                        "-C",
                        str(target),
                        "filter-branch",
                        "-f",
                        "--prune-empty",
                        "--subdirectory-filter",
                        opts["directory"],
                        "--",
                        "--all",
                    ],
                    capture=True,
                )
                original = git(target, "for-each-ref", "--format=%(refname)", "refs/original/")
                for ref in [line for line in original.splitlines() if line]:
                    run(["git", "-C", str(target), "update-ref", "-d", ref])
            current = git(target, "symbolic-ref", "--short", "HEAD")
            if current != "main":
                run(["git", "-C", str(target), "branch", "-m", current, "main"])
        opts["branch_resolved"] = branch
        opts["upstream_sha"] = sha
        removed = cleanup_tree(target)
        removed += drop_paths(target, opts.get("drop"))
        license_info = apply_license(target, opts)
        bases = vendor_bases(target, dry_run)
        manifest = build_manifest(target, opts["title"], opts.get("description") or "")
        manifest["metadata"]["license"] = license_info["metadata"]
        manifest_path = target / "tree-sitter.json"
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
        write_readme(target, upstream, opts, license_info, manifest)
        copied = copy_templates(target)
        audit = audit_license(target)
        return {
            "removed": removed,
            "license": license_info,
            "manifest": manifest,
            "copied": copied,
            "audit": audit,
            "branch": branch,
            "sha": sha,
            "bases": bases,
        }
    except Exception:
        if not dry_run:
            pass
        raise
    finally:
        if created_temp and created_temp.exists():
            shutil.rmtree(created_temp, ignore_errors=True)


def run_checks(target: Path) -> None:
    for step in (
        ["mise", "install"],
        ["mise", "run", "format"],
        ["mise", "run", "test"],
        ["mise", "run", "lint"],
        ["mise", "run", "format:check"],
    ):
        run(step, cwd=target)


def run_verify(target: Path) -> None:
    run(["mise", "run", "verify"], cwd=target)


def commit_repository(target: Path, title: str, upstream: dict, opts: dict) -> str:
    run(["git", "-C", str(target), "add", "--all", "--", "."])
    if opts["fresh"]:
        subject = f"feat: import {title} grammar"
    else:
        subject = f"feat: fork {target.name.removeprefix('tree-sitter-')} from {upstream['owner']}/{upstream['repo']}"
    body = f"Imported from {upstream['web_url']} at {opts['upstream_sha']}."
    if opts["fresh"]:
        body += " Fresh history: upstream history was not carried over."
    if opts["directory"]:
        body += f" Extracted from the {opts['directory']} directory."
    run(["git", "-C", str(target), "commit", "-m", subject, "-m", body])
    return git(target, "rev-parse", "HEAD")


def ensure_clean_registration() -> None:
    paths = [ROOT / "repos.txt", ROOT / "upstreams.toml", ROOT / "bases.toml", ROOT / "README.md"]
    status = run(
        ["git", "-C", str(ROOT), "status", "--porcelain", "--", *[str(p.relative_to(ROOT)) for p in paths]],
        capture=True,
    ).stdout.strip()
    if status:
        raise RuntimeError(f"registration files have local changes: {status}")
    dot = ROOT / "dot-github"
    if dot.is_dir():
        status = run(
            ["git", "-C", str(dot), "status", "--porcelain", "--", "profile/README.md"], capture=True
        ).stdout.strip()
        if status:
            raise RuntimeError(f"dot-github/profile/README.md has local changes: {status}")


def insert_repos_txt(repo: str) -> None:
    path = ROOT / "repos.txt"
    lines = path.read_text().splitlines()
    line = f"{repo} git@github.com:{ORG}/{repo}.git"
    if any(existing.split()[0] == repo for existing in lines if existing.strip() and not existing.startswith("#")):
        sys.exit(f"{repo} is already in repos.txt")
    tree_lines = [i for i, existing in enumerate(lines) if existing.startswith("tree-sitter-")]
    insert_at = tree_lines[-1] + 1 if tree_lines else len(lines)
    for index in tree_lines:
        if lines[index].split()[0] > repo:
            insert_at = index
            break
    lines.insert(insert_at, line)
    path.write_text("\n".join(lines) + "\n")


def append_bases_toml(entries: list[dict]) -> bool:
    if not entries:
        return False
    path = ROOT / "bases.toml"
    existing = path.read_text()
    present = tomllib.loads(existing).get("base", []) if existing.strip() else []
    known = {(e.get("repo"), e.get("source"), e.get("into")) for e in present}
    blocks = []
    for entry in entries:
        key = (entry["repo"], entry["source"], entry["into"])
        if key in known:
            continue
        block = "\n".join(
            [
                "[[base]]",
                f'repo = "{entry["repo"]}"',
                f'source = "{entry["source"]}"',
                f'rev = "{entry["rev"]}"',
                f'path = "{entry["path"]}"',
                f'into = "{entry["into"]}"',
            ]
        )
        blocks.append(block)
        known.add(key)
    if not blocks:
        return False
    path.write_text(existing.rstrip("\n") + "\n\n" + "\n\n".join(blocks) + "\n")
    return True


def append_upstream_toml(repo: str, upstream: dict, opts: dict) -> None:
    path = ROOT / "upstreams.toml"
    existing = path.read_text()
    if f"[{repo}]" in existing:
        sys.exit(f"{repo} is already in upstreams.toml")
    lines = [f"[{repo}]", f'upstream = "{upstream["web_url"]}"', f'branch = "{opts["branch_resolved"]}"']
    if opts["fresh"]:
        lines.append("fresh = true")
    if opts["directory"]:
        lines.append(f'directory = "{opts["directory"]}"')
    lines += [f'forked_at = "{opts["upstream_sha"]}"', f'synced = "{opts["upstream_sha"]}"']
    path.write_text(existing.rstrip("\n") + "\n\n" + "\n".join(lines) + "\n")


def parse_table_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def format_table_row(cells: list[str], widths: list[int] | None = None) -> str:
    if widths is None:
        return "| " + " | ".join(cells) + " |"
    return "| " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(cells)) + " |"


def insert_readme_row(path: Path, cells: list[str], repo: str) -> None:
    lines = path.read_text().splitlines()
    header = next((i for i, line in enumerate(lines) if re.match(r"^\|\s*Language\s*\|", line)), None)
    if header is None:
        raise RuntimeError(f"{path}: no grammar table header")
    separator = header + 1
    rows = []
    index = header + 2
    while index < len(lines) and lines[index].startswith("|"):
        rows.append((index, parse_table_row(lines[index])))
        index += 1
    if any(f"/{repo})" in lines[i] for i, _ in rows):
        sys.exit(f"{repo} is already in {path}")
    padded = " --- " in lines[separator] or "--- " in lines[separator] or " ---" in lines[separator]
    insert_at = next(
        (i for i, (_, row_cells) in enumerate(rows) if row_cells[0].casefold() > cells[0].casefold()), len(rows)
    )
    insert_line = rows[insert_at][0] if insert_at < len(rows) else index
    if not padded:
        new_line = format_table_row(cells)
    else:
        widths = [len(part.strip()) for part in lines[separator].strip("|").split("|")]
        new_line = (
            "| "
            + " | ".join(cell.ljust(widths[i]) if len(cell) < widths[i] else cell for i, cell in enumerate(cells))
            + " |"
        )
    lines.insert(insert_line, new_line)
    path.write_text("\n".join(lines) + "\n")


def register(repo: str, upstream: dict, opts: dict, title: str, push: bool, base_entries: list[dict]) -> None:
    if not opts.get("defer_commit"):
        ensure_clean_registration()
    display = title
    cells = [
        display,
        f"[{repo}](https://github.com/{ORG}/{repo})",
        f"[![release](https://img.shields.io/github/v/release/{ORG}/{repo}?label=&color=1f2a44)](https://github.com/{ORG}/{repo}/releases)",
        f"[{upstream['owner']}/{upstream['repo']}]({upstream['web_url']})",
    ]
    insert_repos_txt(repo)
    append_upstream_toml(repo, upstream, opts)
    changed_bases = append_bases_toml(base_entries)
    insert_readme_row(ROOT / "README.md", cells, repo)
    profile = ROOT / "dot-github" / "profile" / "README.md"
    if profile.is_file():
        insert_readme_row(profile, cells, repo)
    files = ["repos.txt", "upstreams.toml", "README.md"]
    if changed_bases:
        files.append("bases.toml")
    if opts.get("defer_commit"):
        return
    run(["git", "-C", str(ROOT), "add", "--", *files])
    run(["git", "-C", str(ROOT), "commit", "-m", f"feat: register {repo}"])
    if profile.is_file():
        run(["git", "-C", str(ROOT / "dot-github"), "add", "--", "profile/README.md"])
        run(["git", "-C", str(ROOT / "dot-github"), "commit", "-m", f"docs: list {title}"])
    if push:
        for directory in [ROOT, ROOT / "dot-github"]:
            if not (directory / ".git").exists():
                continue
            run(["git", "-C", str(directory), "push", "origin", "main"])


def publish(target: Path, repo: str, description: str) -> None:
    if run(["gh", "auth", "status"], check=False, capture=True).returncode != 0:
        raise RuntimeError("gh is not authenticated")
    existing = gh_json([f"repos/{ORG}/{repo}"])
    if not existing:
        run(["gh", "repo", "create", f"{ORG}/{repo}", "--public", "--description", description[:350]])
    remotes = run(["git", "-C", str(target), "remote"], capture=True).stdout.splitlines()
    if "origin" not in remotes:
        run(["git", "-C", str(target), "remote", "add", "origin", f"git@github.com:{ORG}/{repo}.git"])
    local_sha = git(target, "rev-parse", "main")
    if not existing:
        run(["git", "-C", str(target), "push", "-u", "origin", "main"])
        run(["git", "-C", str(target), "fetch", "--quiet", "origin", "main"])
        remote_sha = git(target, "rev-parse", "origin/main")
        if remote_sha != local_sha:
            raise RuntimeError(f"push mismatch: local {local_sha}, remote {remote_sha}")
    else:
        fetched = run(["git", "-C", str(target), "fetch", "--quiet", "origin", "main"], check=False, capture=True)
        if fetched.returncode != 0:
            run(["git", "-C", str(target), "push", "-u", "origin", "main"])
        else:
            remote_sha = git(target, "rev-parse", "origin/main")
            if remote_sha != local_sha:
                ancestor = run(
                    ["git", "-C", str(target), "merge-base", "--is-ancestor", "origin/main", "main"],
                    check=False,
                    capture=True,
                )
                if ancestor.returncode != 0:
                    raise RuntimeError(f"{ORG}/{repo} exists with unrelated history ({remote_sha} vs {local_sha})")
                run(["git", "-C", str(target), "push", "origin", "main"])
    gh_api(
        [f"repos/{ORG}/{repo}"],
        method="PATCH",
        fields=[
            ("f", f"description={description[:350]}"),
            ("F", "has_issues=true"),
            ("F", "has_wiki=false"),
            ("F", "has_projects=false"),
            ("f", "default_branch=main"),
        ],
    )
    labels = None
    for _ in range(10):
        labels = gh_json([f"repos/{ORG}/{repo}/labels", "--paginate"])
        if labels:
            break
        time.sleep(2)
    if isinstance(labels, list):
        names = {label["name"] for label in labels}
        for name in names - set(LABELS):
            gh_api([f"repos/{ORG}/{repo}/labels/{urllib.parse.quote(name, safe='')}"], method="DELETE", check=False)
        for name, (color, desc) in LABELS.items():
            encoded = urllib.parse.quote(name, safe="")
            if name in names:
                gh_api(
                    [f"repos/{ORG}/{repo}/labels/{encoded}"],
                    method="PATCH",
                    fields=[("f", f"color={color}"), ("f", f"description={desc}")],
                )
            else:
                gh_api(
                    [f"repos/{ORG}/{repo}/labels"],
                    method="POST",
                    fields=[
                        ("f", f"name={name}"),
                        ("f", f"color={color}"),
                        ("f", f"description={desc}"),
                    ],
                )


def metadata_path(target: Path) -> Path:
    return target / ".git" / "gg-add.json"


def save_metadata(target: Path, meta: dict) -> None:
    path = metadata_path(target)
    path.write_text(json.dumps(meta, indent=2) + "\n")


def load_metadata(target: Path) -> dict | None:
    path = metadata_path(target)
    if not path.is_file():
        return None
    return json.loads(path.read_text())


def main() -> int:
    parsed_upstream = parse_upstream(positional())
    repo = option("name") or default_name(parsed_upstream)
    if not repo.startswith("tree-sitter-"):
        sys.exit("repository name must start with tree-sitter-")
    opts = {
        "apply": flag("apply"),
        "branch": option("branch"),
        "directory": option("directory"),
        "fresh": flag("fresh"),
        "title": option("title"),
        "license": option("license"),
        "accept_audit": flag("accept-license-audit"),
        "local_only": flag("local-only"),
        "skip_checks": flag("skip-checks"),
        "skip_register": flag("skip-register"),
        "push_polyrepo": flag("push-polyrepo"),
        "drop": option("drop"),
        "resume": flag("resume"),
        "defer_commit": flag("defer-commit"),
    }
    apply = opts["apply"] or opts["resume"]
    target = ROOT / repo
    if opts["resume"]:
        if not target.is_dir():
            sys.exit(f"nothing to resume: {target} is missing")
        meta = load_metadata(target)
        if meta is None:
            sys.exit(f"nothing to resume: {metadata_path(target)} is missing")
        upstream = meta["upstream"]
        saved = meta["opts"]
        for key in ("branch", "branch_resolved", "directory", "fresh", "license", "drop", "upstream_sha"):
            opts[key] = saved.get(key)
        opts["title"] = opts["title"] or saved.get("title")
        title = meta["title"]
        description = meta["description"]
        bases = meta.get("bases", [])
        audit = meta.get("audit", [])
        if not opts["local_only"] and not opts["skip_register"] and not opts["defer_commit"]:
            ensure_clean_registration()
        if not opts["local_only"] and not meta.get("published"):
            if run(["gh", "auth", "status"], check=False, capture=True).returncode != 0:
                sys.exit("gh is not authenticated")
    else:
        upstream = parsed_upstream
        if not opts["apply"]:
            print(f"DRY RUN: {repo} from {upstream['web_url']} (pass --apply to write/publish)")
        if target.exists():
            sys.exit(f"{target} already exists")
        if opts["apply"] and not opts["local_only"] and not opts["skip_register"] and not opts["defer_commit"]:
            ensure_clean_registration()
        if opts["apply"] and not opts["local_only"]:
            if run(["gh", "auth", "status"], check=False, capture=True).returncode != 0:
                sys.exit("gh is not authenticated")
            if gh_json([f"repos/{ORG}/{repo}"]):
                sys.exit(f"{ORG}/{repo} already exists on GitHub")
        if opts["apply"]:
            target.parent.mkdir(parents=True, exist_ok=True)
        else:
            tempdir = Path(
                tempfile.mkdtemp(prefix="gg-add-dry-", dir=ROOT / "reports" if (ROOT / "reports").exists() else None)
            )
            target = tempdir / repo
        try:
            prepared = prepare_repository(target, upstream, opts, dry_run=not opts["apply"])
        except Exception as error:
            if not opts["apply"] and "tempdir" in locals():
                shutil.rmtree(tempdir, ignore_errors=True)
            sys.exit(str(error))
        manifest = prepared["manifest"]
        description = manifest["metadata"]["description"]
        title = opts["title"] or manifest["grammars"][0].get("title") or camel_case(repo.removeprefix("tree-sitter-"))
        opts["title"] = title
        opts["branch_resolved"] = prepared["branch"]
        opts["upstream_sha"] = prepared["sha"]
        bases = prepared["bases"]
        audit = prepared["audit"]
        if not opts["apply"]:
            print(
                json.dumps(
                    {
                        "repo": repo,
                        "upstream": upstream["web_url"],
                        "branch": prepared["branch"],
                        "sha": prepared["sha"],
                        "license": prepared["license"],
                        "removed": prepared["removed"],
                        "templates": prepared["copied"],
                        "audit": audit,
                        "bases": bases,
                        "title": title,
                        "description": description,
                    },
                    indent=2,
                )
            )
            if audit:
                print(
                    "license/provenance audit has findings; review them before --apply with --accept-license-audit",
                    file=sys.stderr,
                )
            shutil.rmtree(tempdir, ignore_errors=True)
            return 0
        meta = {
            "repo": repo,
            "upstream": upstream,
            "opts": opts,
            "title": title,
            "description": description,
            "license": prepared["license"],
            "bases": bases,
            "audit": audit,
            "published": False,
        }
        save_metadata(target, meta)
    if audit:
        print("license/provenance audit findings:")
        for finding in audit:
            print("  " + finding)
        if not opts["accept_audit"]:
            sys.exit("license audit findings need review; pass --accept-license-audit to proceed")
    has_head = (
        run(
            ["git", "-C", str(target), "rev-parse", "--verify", "--quiet", "HEAD"], check=False, capture=True
        ).returncode
        == 0
    )
    dirty = bool(run(["git", "-C", str(target), "status", "--porcelain"], capture=True).stdout.strip())
    if not opts["skip_checks"] and not (opts["resume"] and has_head and not dirty):
        try:
            run_checks(target)
        except Exception as error:
            sys.exit(f"grammar checks failed; inspect {target}\n{error}")
    if not has_head or dirty:
        commit = commit_repository(target, title, upstream, opts)
        meta["commit"] = commit
        save_metadata(target, meta)
        print(f"committed {repo} at {commit}")
    if not opts["skip_checks"]:
        try:
            run_verify(target)
        except Exception as error:
            sys.exit(f"verify failed; inspect {target}\n{error}")
    if not opts["local_only"]:
        if not meta.get("published"):
            try:
                publish(target, repo, description)
            except Exception as error:
                sys.exit(f"publish failed; local repository kept at {target}\n{error}")
            meta["published"] = True
            save_metadata(target, meta)
            print(f"published https://github.com/{ORG}/{repo}")
        if not opts["skip_register"]:
            try:
                register(repo, upstream, opts, title, opts["push_polyrepo"], bases)
            except Exception as error:
                sys.exit(f"registration failed; grammar repo is published\n{error}")
            print(f"registered {repo}")
    print(f"done: {repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
