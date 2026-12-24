---
type: Concept
title: Area Map
x-ai-rulez:
  kind: context
  id: area-map
  metadata:
    priority: high
---

# Area Map

- `repos.txt`: the repositories this workspace clones, all under `github.com/grammar-grove`
- `upstreams.toml`: where each grammar was forked from and the last upstream commit merged
- `bases.toml`: the grammar files vendored from another repository, written and checked by `grammars:sync`
- `mise.toml`, `mise-tasks/`: root-only tasks (`setup:*`, `repos:*`, `upstream:status`, `worktree:*`, `ai-rulez:*`, `lint`,
  `format`); grammar development tasks live in each grammar repository
- `templates/`: the shared grammar files (`grammar/`) and the per-repository exceptions (`overrides/`), applied by
  `grammars:sync`
- `.ai-rulez/`: governance for the whole workspace; grammar repositories carry none of their own
- `tree-sitter-<language>/`: one grammar each (`grammar.js`, `src/`, `queries/`, `test/`)
- `dot-github/`: organization profile, brand assets, issue forms and the CI workflow every grammar calls
- `.worktrees/<repo>/<branch>`: every git worktree (gitignored)

The grammars are consumed by `xberg-io/tree-sitter-language-pack`, which pins each by commit in
`sources/language_definitions.json`. Nothing here is published to a package registry.
