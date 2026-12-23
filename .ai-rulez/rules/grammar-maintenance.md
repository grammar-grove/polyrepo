---
type: Decision
title: Grammar Maintenance
x-ai-rulez:
  kind: rule
  id: grammar-maintenance
  metadata:
    priority: critical
---

- Accept only permissively licensed grammars: MIT, Apache-2.0, BSD-2/3-Clause, ISC, 0BSD, Unlicense or CC0-1.0. No license, copyleft or source-available means no fork. Our work is MIT; upstream license files, notices and copyright lines stay (the `add-grammar` skill has the table).
- A grammar repository holds only the grammar (`grammar.js`, `grammar/`, `src/`, `queries/`, `test/`, `tree-sitter.json`), its license, README, and the shared mise, poly, editor and CI files. No language bindings, package manifests, lint configs of other tools or registry publishing.
- Change `grammar.js` (or `grammar/`) and add a corpus case under `test/corpus/` for every fix. Never edit `src/parser.c`, `src/grammar.json` or `src/node-types.json` by hand.
- Run `mise run test`, `mise run lint` and `mise run format`, then commit the regenerated `src/` with the change; CI (`mise run verify`) fails on stale output. `tree-sitter-sql` does not commit its parser.
- Never rewrite or force-push `main`: consumers pin commits by SHA.
- Releases are GitHub tags and releases only, never a package registry. Raise `metadata.version` in `tree-sitter.json` in the change to release (patch: parse fix; minor: new syntax; major, or minor before 1.0: node names or tree shape change). CI tags and releases it once checks pass on `main`. Never tag by hand or move a released tag.
- CI and tool versions are identical across grammars: change them in `dot-github/.github/workflows/`, not in one repository.
- Write `mise.lock` with the mise version CI installs (pinned in `xberg-io/actions/setup-mise`): `mise x github:jdx/mise@<version> -- mise lock`, after `mise trust` with that same binary. A newer mise writes a format CI cannot read.
- `tree-sitter-language-pack` consumes these grammars. Its pins are its owner's to change: do not edit that repository from here.
