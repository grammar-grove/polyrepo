---
type: Decision
title: Grammar Maintenance
x-ai-rulez:
  kind: rule
  id: grammar-maintenance
  metadata:
    priority: critical
---

- Accept only permissively licensed grammars: MIT, Apache-2.0, BSD-2/3-Clause, ISC, 0BSD, Unlicense or CC0-1.0. No license, copyleft or source-available means no fork. Our work is MIT; upstream license files, notices and copyright lines stay (the `add-grammar` skill has the table). The test covers every file, not only `LICENSE`: snippets pasted into scanners (StackOverflow and CodeReview answers are CC BY-SA, so copyleft) are rewritten from the specification or the grammar is not forked.
- Exceptions, each decided by the owner for the named files only and never a precedent: `tree-sitter-perl` (`src/tsp_intuit_more.h`, and `grammar.js` where it follows `perly.y`, under Perl's Artistic option); `tree-sitter-gitcommit` (translated git status strings, git being GPL-2.0); `tree-sitter-eex` (upstream declares MIT only in its package manifests and has no license file). Anything else not on the list is stopped and raised with the owner. Accepted as they are, not to be rewritten: history that holds CC BY-SA comment or escape snippets since replaced (`crystal`, `c`, `sql`, `make` and others), history files under permissive licenses missing from the list above or Artistic-2.0 (`bash`, `mojo`, `typst`, and `python`'s PSF-2.0 copies of CPython's grammar tests); and, in history only, a test file in `java` that follows the Java Language Specification's examples and a few short UI strings in `po`. Also in history only: `d` test snippets copied from DMD's tests and dlang.org under BSL-1.0; and the Contributor Covenant `CODE_OF_CONDUCT.md` (CC BY 4.0) in `compact`, `d` and `systemtap`.
- Upstream history that holds non-permissive content (proprietary code in tests) is never carried over. With the owner's approval, publish fresh history and our own tests (`fresh = true` in `upstreams.toml`, as `tree-sitter-actionscript`).
- A grammar repository holds only the grammar (`grammar.js`, `grammar/`, `src/`, `queries/`, `test/`, `tree-sitter.json`), its license, README, and the shared mise, poly, editor and CI files. No language bindings, package manifests, lint configs of other tools or registry publishing.
- A file a grammar extends and another repository owns is listed in the polyrepo's `bases.toml` (`repo`, `source`, `rev`, `path`, `into`), never pulled through a package manager. `mise run grammars:sync` writes it with a provenance header and `--check` fails on any difference; never edit it, make the change in the child's `grammar.js`. The source must be permissively licensed and the child's `LICENSE` keeps its copyright lines. `rev` is raised only by hand, after `mise run upstream:status` shows the source moved; then sync, test and release the child.
- Change `grammar.js` (or `grammar/`) and add a corpus case under `test/corpus/` for every fix. Never edit `src/parser.c`, `src/grammar.json` or `src/node-types.json` by hand.
- Parsers use ABI 15 (`tree-sitter generate --abi 15`) with one tree-sitter CLI version, the latest release, in every grammar. Upgrade all grammars together and release each.
- A parser too large for GitHub's 100 MB limit is compacted and committed (`tree-sitter-sql`) or, if it still does not fit, left uncommitted with `grammar.json`, `node-types.json` and the scanner checked for staleness.
- Scanner state is capped at 1024 bytes: `serialize` returns what it wrote and never writes past it, `deserialize` resets all state, and deeply nested input gives a parse error, not an abort. A memory-safety fix gets a corpus case that fails without it where input can reach it.
- Run `mise run test`, `mise run lint` and `mise run format`, then commit the regenerated `src/` with the change; CI fails on stale or uncommitted output (`mise run verify`, then an untracked-file check on `src/`).
- Never rewrite or force-push `main`: consumers pin commits by SHA.
- Releases are GitHub tags and releases only, never a package registry. Raise `metadata.version` in `tree-sitter.json` in the change to release (patch: parse fix; minor: new syntax, node names or tree shape change). Every grammar starts at `0.1.0` and stays below `1.0.0`: there are no major releases, and upstream version numbers are not carried over (owner's decision). CI tags and releases it once checks pass on `main`. Never tag by hand or move a released tag.
- CI, tool versions and lint, editor and git settings are identical across grammars. Edit `templates/grammar/` and run `mise run grammars:sync`, never a shared file in one repository; a repository that must differ gets the whole file under `templates/overrides/<repo>/`. CI itself lives in `dot-github/.github/workflows/`.
- Upgrade the CLI or ABI with `mise run grammars:upgrade <cli> <abi>`, then review, commit and push each repository.
- CI runs on Linux only: no macOS or Windows jobs (owner's decision, GitHub runner capacity). Poll with `gh run watch --interval 60`; the API rate limit is shared by all agents.
- Write `mise.lock` with the mise version CI installs (pinned in `xberg-io/actions/setup-mise`): `mise x github:jdx/mise@<version> -- mise lock`, after `mise trust` with that same binary. A newer mise writes a format CI cannot read.
- `tree-sitter-language-pack` consumes these grammars. Its pins are its owner's to change: do not edit that repository from here.
