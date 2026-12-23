---
type: Decision
title: Grammar Maintenance
x-ai-rulez:
  kind: rule
  id: grammar-maintenance
  metadata:
    priority: critical
---

- Change `grammar.js` (or `grammar/`) and add a corpus case under `test/corpus/` for every fix. Never edit `src/parser.c`, `src/grammar.json` or `src/node-types.json` by hand.
- Run `mise run test`, `mise run lint` and `mise run format` in the grammar repository, then commit the regenerated `src/` with the change; CI (`mise run verify`) fails on stale output. `tree-sitter-sql` does not commit its parser.
- Never rewrite or force-push `main`: `tree-sitter-language-pack` pins commits by SHA.
- A change reaches users only when the pin in `tree-sitter-language-pack` moves: update `rev` in `sources/language_definitions.json` there.
- Accept only permissively licensed grammars. Our work is MIT; keep upstream license files, notices and copyright lines (`CONTRIBUTING.md`, "Licensing a fork").
- Release by raising `metadata.version` in `tree-sitter.json`; CI creates the GitHub tag and release. Never tag by hand or publish to a package registry.
- Keep repositories minimal: no language bindings, package manifests or registry publishing. CI changes go in `dot-github/.github/workflows/grammar-ci.yml`, so every grammar stays identical.
- Write `mise.lock` with the mise version CI installs (pinned in `xberg-io/actions/setup-mise`), not a newer local one, which writes a lockfile format CI cannot read: `mise x github:jdx/mise@<version> -- mise lock`, after `mise trust` with that same binary.
