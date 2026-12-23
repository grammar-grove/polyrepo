---
type: Playbook
title: Add Grammar
description: Fork a new tree-sitter grammar into Grammar Grove. Use when a grammar-request issue is accepted or a new grammar must be maintained here.
x-ai-rulez:
  kind: skill
  id: add-grammar
  metadata:
    priority: medium
    name: add-grammar
---

# Add Grammar

1. Check the upstream license allows forking, then `gh repo fork <upstream> --org grammar-grove --clone=false`.
2. Leave the fork network: repository Settings, Danger Zone, "Leave fork network". It is irreversible and `gh` has no command for it, so ask the user first. Confirm `gh api repos/grammar-grove/<repo> --jq .fork` is `false`. A detached repository can ignore pushes until Actions is reset: set `gh api -X PUT repos/grammar-grove/<repo>/actions/permissions -F enabled=false`, then `-F enabled=true`.
3. Rename the default branch to `main`.
4. Copy the layout from an existing grammar: `mise.toml`, `mise.lock`, `toolchains.toml`, `poly.toml`, `.gitignore`, `.gitattributes`, `.editorconfig`, `.github/workflows/ci.yml`, `README.md`. Remove everything else except `grammar.js`, `grammar/`, `src/`, `queries/`, `test/`, `tree-sitter.json` and `LICENSE`.
5. Enable issues; disable wiki and projects; keep the labels `bug`, `grammar-request`, `upstream-sync`.
6. In the polyrepo, add the repository to `repos.txt`, `upstreams.toml`, the `poly.toml` discovery excludes and the README table; add it to `dot-github/profile/README.md`.
7. Point the grammar's entry in `tree-sitter-language-pack` at the new repository.
