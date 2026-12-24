---
type: Playbook
title: Sync Upstream
description: Merge new upstream commits or pull requests into a Grammar Grove grammar. Use when upstream:status reports unmerged commits or a fix exists upstream.
x-ai-rulez:
  kind: skill
  id: sync-upstream
  metadata:
    priority: medium
    name: sync-upstream
---

# Sync Upstream

1. `mise run upstream:status` lists unmerged commits per grammar. An upstream may have moved off GitHub
   (`tree-sitter-djot` is on Codeberg): `upstreams.toml` holds the live URL.
2. In a worktree of the grammar, `git fetch <upstream> <branch>` (both from `upstreams.toml`), then
   `git merge FETCH_HEAD`. Merge, never rebase.
3. Resolve modify/delete conflicts on removed files by keeping them deleted, and `git rm` any such file the merge adds.
4. For conflicts in `src/`, take either side, then `mise run generate`.
5. `mise run test`, `mise run lint`, `mise run format`, commit, `mise run verify`.
6. Set `synced` in `upstreams.toml` to the merged upstream commit and commit that in the polyrepo.

For open pull requests, follow "Upstream pull requests" in the `add-grammar` skill.
