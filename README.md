<!-- markdownlint-disable MD033 MD041 -->
<div align="center">

<img src="https://raw.githubusercontent.com/grammar-grove/.github/main/profile/assets/banner.svg" alt="Grammar Grove" width="820">

</div>

# Grammar Grove polyrepo

Polyrepo workspace for the [Grammar Grove](https://github.com/grammar-grove) organization: maintained
[Tree-sitter](https://tree-sitter.github.io/tree-sitter/) grammars, looked after by AI agents. They exist to be consumed
by [tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack). Versions are GitHub tags and
releases; nothing is **published** to a package registry.

This repository tracks only workspace orchestration: the repository registry, fork origins, AI governance, tasks and
lint config. Every subdirectory below is an independent git repository, cloned by `mise run setup:clone` and ignored
here.

## Grammars

| Repository | Forked from | Language pack name |
|------------|-------------|--------------------|
| [tree-sitter-bash](https://github.com/grammar-grove/tree-sitter-bash) | [tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash) | `bash` |
| [tree-sitter-c](https://github.com/grammar-grove/tree-sitter-c) | [tree-sitter/tree-sitter-c](https://github.com/tree-sitter/tree-sitter-c) | `c` |
| [tree-sitter-dockerfile](https://github.com/grammar-grove/tree-sitter-dockerfile) | [camdencheek/tree-sitter-dockerfile](https://github.com/camdencheek/tree-sitter-dockerfile) | `dockerfile` |
| [tree-sitter-make](https://github.com/grammar-grove/tree-sitter-make) | [alemuller/tree-sitter-make](https://github.com/alemuller/tree-sitter-make) | `make` |
| [tree-sitter-sql](https://github.com/grammar-grove/tree-sitter-sql) | [DerekStride/tree-sitter-sql](https://github.com/DerekStride/tree-sitter-sql) | `sql` |

All were detached from their GitHub fork networks. [`upstreams.toml`](upstreams.toml) records each origin, the commit it
was forked at and the last upstream commit merged.

[`.github`](https://github.com/grammar-grove/.github) (cloned as `dot-github/`) holds the organization profile, brand
assets, issue forms and the CI workflow every grammar calls. [`repos.txt`](repos.txt) is the source of truth for what
gets cloned.

## Setup

You need [mise](https://mise.jdx.dev), SSH access to GitHub, a C compiler, and
[`ai-rulez`](https://github.com/Goldziher/ai-rulez) on `PATH` for the git hooks (`npm install -g ai-rulez@latest`).

```sh
git clone git@github.com:grammar-grove/polyrepo.git grammar-grove
cd grammar-grove
mise trust
mise run setup    # setup:clone, setup:hooks, setup:subrepos, setup:ai-rulez
```

## Tasks

| Task | Does |
|------|------|
| `setup` | Clone every repository, install hooks, generate AI configuration |
| `upstream:status` | List upstream commits each grammar has not merged |
| `repos:status`, `repos:pull` | Show or fast-forward every repository |
| `worktree:add <repo> <branch>`, `worktree:remove` | Manage worktrees under `.worktrees/` |
| `ai-rulez:check`, `ai-rulez:update` | Verify or update the generated AI configuration |
| `lint`, `format`, `format:check` | Poly over the root files |

Each grammar has the same tasks: `mise run generate`, `test`, `verify`, `lint`, `format`.

## Working with agents

Start an agent at this root. Conventions live in [`.ai-rulez/`](.ai-rulez/), as in our other polyrepos:

- [`rules/grammar-maintenance.md`](.ai-rulez/rules/grammar-maintenance.md): what we accept (permissive licenses only),
  what a grammar repository holds, releases.
- [`skills/add-grammar`](.ai-rulez/skills/add-grammar/SKILL.md): license handling, forking, detaching, merging upstream
  pull requests, layout.
- [`skills/sync-upstream`](.ai-rulez/skills/sync-upstream/SKILL.md): merging new upstream commits.

The generated `AGENTS.md`, `CLAUDE.md` and per-harness files are gitignored. `tree-sitter-language-pack` pins each
grammar by commit and moves those pins itself.

## License

[MIT](LICENSE). Each grammar carries its own license with its upstream authors' copyright.
