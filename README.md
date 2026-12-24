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

| Language | Repository | Release | Forked from |
|---|---|---|---|
| ABL | [tree-sitter-abl](https://github.com/grammar-grove/tree-sitter-abl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-abl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-abl/releases) | [usagi-coffee/tree-sitter-abl](https://github.com/usagi-coffee/tree-sitter-abl) |
| ABNF | [tree-sitter-abnf](https://github.com/grammar-grove/tree-sitter-abnf) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-abnf?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-abnf/releases) | [jmitchell/tree-sitter-abnf](https://github.com/jmitchell/tree-sitter-abnf) |
| Agda | [tree-sitter-agda](https://github.com/grammar-grove/tree-sitter-agda) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-agda?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-agda/releases) | [tree-sitter/tree-sitter-agda](https://github.com/tree-sitter/tree-sitter-agda) |
| Bash | [tree-sitter-bash](https://github.com/grammar-grove/tree-sitter-bash) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-bash?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-bash/releases) | [tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash) |
| Beancount | [tree-sitter-beancount](https://github.com/grammar-grove/tree-sitter-beancount) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-beancount?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-beancount/releases) | [polarmutex/tree-sitter-beancount](https://github.com/polarmutex/tree-sitter-beancount) |
| C | [tree-sitter-c](https://github.com/grammar-grove/tree-sitter-c) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-c?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-c/releases) | [tree-sitter/tree-sitter-c](https://github.com/tree-sitter/tree-sitter-c) |
| Crystal | [tree-sitter-crystal](https://github.com/grammar-grove/tree-sitter-crystal) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-crystal?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-crystal/releases) | [keidax/tree-sitter-crystal](https://github.com/keidax/tree-sitter-crystal) |
| Djot | [tree-sitter-djot](https://github.com/grammar-grove/tree-sitter-djot) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-djot?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-djot/releases) | [treeman/tree-sitter-djot](https://codeberg.org/treeman/tree-sitter-djot) |
| Dockerfile | [tree-sitter-dockerfile](https://github.com/grammar-grove/tree-sitter-dockerfile) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-dockerfile?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-dockerfile/releases) | [camdencheek/tree-sitter-dockerfile](https://github.com/camdencheek/tree-sitter-dockerfile) |
| GraphQL | [tree-sitter-graphql](https://github.com/grammar-grove/tree-sitter-graphql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-graphql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-graphql/releases) | [bkegley/tree-sitter-graphql](https://github.com/bkegley/tree-sitter-graphql) |
| Koka | [tree-sitter-koka](https://github.com/grammar-grove/tree-sitter-koka) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-koka?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-koka/releases) | [koka-community/tree-sitter-koka](https://github.com/koka-community/tree-sitter-koka) |
| Koto | [tree-sitter-koto](https://github.com/grammar-grove/tree-sitter-koto) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-koto?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-koto/releases) | [koto-lang/tree-sitter-koto](https://github.com/koto-lang/tree-sitter-koto) |
| Make | [tree-sitter-make](https://github.com/grammar-grove/tree-sitter-make) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-make?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-make/releases) | [alemuller/tree-sitter-make](https://github.com/alemuller/tree-sitter-make) |
| Motoko | [tree-sitter-motoko](https://github.com/grammar-grove/tree-sitter-motoko) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-motoko?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-motoko/releases) | [polychromatist/tree-sitter-motoko](https://github.com/polychromatist/tree-sitter-motoko) |
| PlantUML | [tree-sitter-plantuml](https://github.com/grammar-grove/tree-sitter-plantuml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-plantuml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-plantuml/releases) | [Decodetalkers/tree_sitter_plantuml](https://github.com/Decodetalkers/tree_sitter_plantuml) |
| PostScript | [tree-sitter-postscript](https://github.com/grammar-grove/tree-sitter-postscript) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-postscript?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-postscript/releases) | [smoeding/tree-sitter-postscript](https://github.com/smoeding/tree-sitter-postscript) |
| Promela | [tree-sitter-promela](https://github.com/grammar-grove/tree-sitter-promela) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-promela?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-promela/releases) | [siraben/tree-sitter-promela](https://github.com/siraben/tree-sitter-promela) |
| Reason | [tree-sitter-reason](https://github.com/grammar-grove/tree-sitter-reason) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-reason?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-reason/releases) | [danielo515/tree-sitter-reason](https://github.com/danielo515/tree-sitter-reason) |
| Snakemake | [tree-sitter-snakemake](https://github.com/grammar-grove/tree-sitter-snakemake) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-snakemake?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-snakemake/releases) | [osthomas/tree-sitter-snakemake](https://github.com/osthomas/tree-sitter-snakemake) |
| SQL | [tree-sitter-sql](https://github.com/grammar-grove/tree-sitter-sql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-sql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-sql/releases) | [DerekStride/tree-sitter-sql](https://github.com/DerekStride/tree-sitter-sql) |
| TLA+ | [tree-sitter-tlaplus](https://github.com/grammar-grove/tree-sitter-tlaplus) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-tlaplus?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-tlaplus/releases) | [tlaplus-community/tree-sitter-tlaplus](https://github.com/tlaplus-community/tree-sitter-tlaplus) |
| Typst | [tree-sitter-typst](https://github.com/grammar-grove/tree-sitter-typst) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-typst?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-typst/releases) | [uben0/tree-sitter-typst](https://github.com/uben0/tree-sitter-typst) |
| Wolfram | [tree-sitter-wolfram](https://github.com/grammar-grove/tree-sitter-wolfram) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-wolfram?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-wolfram/releases) | [LumaKernel/tree-sitter-wolfram](https://github.com/LumaKernel/tree-sitter-wolfram) |
| XQuery | [tree-sitter-xquery](https://github.com/grammar-grove/tree-sitter-xquery) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-xquery?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-xquery/releases) | [grantmacken/tree-sitter-xquery](https://github.com/grantmacken/tree-sitter-xquery) |
| YAML | [tree-sitter-yaml](https://github.com/grammar-grove/tree-sitter-yaml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-yaml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-yaml/releases) | [tree-sitter-grammars/tree-sitter-yaml](https://github.com/tree-sitter-grammars/tree-sitter-yaml) |
| Yul | [tree-sitter-yul](https://github.com/grammar-grove/tree-sitter-yul) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-yul?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-yul/releases) | [emilbayes/tree-sitter-yul](https://github.com/emilbayes/tree-sitter-yul) |

All are detached from their GitHub fork networks. [`upstreams.toml`](upstreams.toml) records each origin, the commit it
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
| `grammars:sync [--check]` | Apply the shared files in [`templates/`](templates/) to every grammar, or report drift |
| `grammars:upgrade <cli> <abi>` | Move every grammar to a tree-sitter CLI version and parser ABI |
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

Parsers are generated with ABI 15, so consumers need a tree-sitter runtime 0.25 or newer.

The generated `AGENTS.md`, `CLAUDE.md` and per-harness files are gitignored. `tree-sitter-language-pack` pins each
grammar by commit and moves those pins itself.

## License

[MIT](LICENSE). Each grammar carries its own license with its upstream authors' copyright.
