---
type: Playbook
title: Sync Upstream
description: Merge new upstream commits into a Grammar Grove grammar. Use when upstream:status reports unmerged commits or a fix exists upstream.
x-ai-rulez:
  kind: skill
  id: sync-upstream
  metadata:
    priority: medium
    name: sync-upstream
---

# Sync Upstream

1. `mise run upstream:status` lists unmerged commits per grammar.
2. In a worktree of the grammar, `git fetch <upstream> <branch>` (both from `upstreams.toml`), then `git merge FETCH_HEAD`. Merge, never rebase.
3. Upstream still carries bindings and publishing files. Resolve those modify/delete conflicts by keeping them deleted, and `git rm` any such file the merge adds.
4. For conflicts in `src/`, take either side, then `mise run generate`.
5. `mise run test`, `mise run lint`, `mise run format`, `mise run verify` (after committing).
6. Set `synced` in `upstreams.toml` to the merged upstream commit and commit that in the polyrepo.
7. For open upstream pull requests, follow "Bring in upstream pull requests" in `CONTRIBUTING.md`.
