---
type: Decision
title: Polyrepo Development
x-ai-rulez:
  kind: rule
  id: polyrepo-development
  metadata:
    priority: critical
---

- This root tracks only orchestration files (`git ls-files` lists them). Each directory in `repos.txt` is its own git repository: run git, tasks and commits inside it, never stage its files from the root.
- `repos.txt` is the full set of managed repositories. Add a repository to it and run `mise run setup:clone`; do not create other top-level directories. Local scratch goes in `reports/` (ignored).
- Work on a branch in a worktree: `mise run worktree:add <repo> <branch>`, one worktree per agent, and `mise run worktree:remove <repo> <branch>` once merged.
- `mise run repos:pull` brings repositories up to date (fast-forward only); `mise run repos:status` shows branches and local changes.
- Regenerate governance with `mise run setup:ai-rulez`; verify it with `mise run ai-rulez:check`.
