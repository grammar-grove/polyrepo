# Contributing

How Grammar Grove takes on a grammar and maintains it. Agents and people follow the same steps.

## What we accept

Only permissively licensed grammars: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, 0BSD, Unlicense or CC0-1.0,
alone or as a choice (`MIT OR Apache-2.0`). Reject a repository with no license, or with a copyleft or
source-available one (GPL, LGPL, AGPL, MPL, EPL, BUSL and the like). Check every vendored file too, the scanner
included, not only the `LICENSE` file.

## Licensing a fork

Our work is MIT. We cannot relicense code whose copyright belongs to others, so upstream terms and notices stay.

| Upstream license | `LICENSE` | Also keep | `metadata.license` in `tree-sitter.json` |
|------------------|-----------|-----------|------------------------------------------|
| MIT | upstream's, with its copyright lines, plus ours | nothing | `MIT` |
| A choice that includes MIT | the MIT text | the other license file, for dual licensing | unchanged, such as `MIT OR Apache-2.0` |
| 0BSD, Unlicense, CC0-1.0 | MIT | nothing | `MIT` |
| Apache-2.0, BSD, ISC | MIT, for our changes | `LICENSE-<SPDX id>` and any `NOTICE`, unchanged | both, such as `Apache-2.0 AND MIT` |

Our copyright line is `Copyright (c) <year> Grammar Grove contributors`. Say in the README what covers what when
there is more than one license.

## Add a grammar

1. **Check the license** against the two sections above.
2. **Fork**: `gh repo fork <owner>/<repo> --org grammar-grove --clone=false`.
3. **Detach** the fork: repository Settings, Danger Zone, "Leave fork network". It is irreversible and `gh` has no
   command for it, so an agent asks first. Confirm `gh api repos/grammar-grove/<repo> --jq .fork` prints `false`, then
   reset Actions, or pushes may be ignored: `gh api -X PUT repos/grammar-grove/<repo>/actions/permissions -F
   enabled=false`, then `-F enabled=true`.
4. **Default branch** is `main`. Rename it if needed.
5. **Bring in open upstream fixes** (next section).
6. **Clean up**. Keep only `grammar.js`, `grammar/`, `src/`, `queries/`, `test/`, `tree-sitter.json`, `LICENSE*`,
   `NOTICE` and the files from step 7. Remove the whole previous `.github/`, language bindings, package manifests,
   lockfiles, publishing and release scripts, docs sites and examples. Keep `package.json` only if `grammar.js` needs
   it (ES modules), and a script only if CI or the language pack runs it.
7. **Set up poly, mise and CI**: copy `mise.toml`, `mise.lock`, `toolchains.toml`, `poly.toml`, `.gitignore`,
   `.gitattributes`, `.editorconfig`, `.github/workflows/ci.yml` and `README.md` from
   [tree-sitter-c](https://github.com/grammar-grove/tree-sitter-c), then adapt the README. Never copy another
   repository's `.github/` beyond `ci.yml`: issue forms and workflows come from `grammar-grove/.github`.
8. **Format and lint**: `mise run format`, `mise run lint`, then `mise run test` and, after committing, `mise run
   verify`.
9. **Settings**: issues on, wiki and projects off, labels `bug`, `grammar-request` and `upstream-sync` only.
10. **Register** it here: `repos.txt`, `upstreams.toml`, the `poly.toml` discovery excludes, the README table, and the
    table in `dot-github/profile/README.md`.
11. **Point the language pack** at it (below).

## Bring in upstream pull requests

Open pull requests upstream often hold the fixes that made the fork worth it.

1. List them: `gh pr list -R <owner>/<repo> --state open --limit 200`.
2. Read each diff before running anything from it: `tree-sitter generate` executes `grammar.js` as JavaScript and
   compiles `scanner.c`. Skip pull requests that only touch bindings, packaging or CI, and ones you cannot justify.
3. Merge, preserving the authors' commits. Never squash, rebase or copy the change by hand:

   ```sh
   git fetch https://github.com/<owner>/<repo>.git pull/<number>/head
   git merge --no-ff FETCH_HEAD -m "merge: upstream #<number>, <title>"
   ```

4. Resolve conflicts, take either side of `src/` and regenerate it, add a corpus case if the pull request has none,
   and run `mise run test`. Abandon a merge that breaks tests you cannot fix.
5. Add the numbers you merged to `merged_prs` for the grammar in `upstreams.toml`.

The same applies later: `mise run upstream:status` lists new commits on the upstream branch.

## Releases

Releases are GitHub tags and releases only. Nothing is published to npm, crates.io, PyPI or any other registry.

- The version is `metadata.version` in `tree-sitter.json`, our own semantic version line. It starts one patch above the
  version at fork time.
- Raise it in the change you want released: patch for a parse fix, minor for new syntax, major (or minor before 1.0)
  when node names or the tree shape change, because queries depend on them.
- When CI passes on `main`, the shared `grammar-release.yml` workflow tags `v<version>` and creates the GitHub release.
  Do not tag by hand, and never move or delete a released tag.

## The language pack

[tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack) pins each grammar by commit, so a
change reaches users only when that pin moves. In its `sources/language_definitions.json`, set `repo`, `branch` and
`rev` (the released commit), and `license` when GitHub cannot detect it, then regenerate its lock with its own tasks.

## Changing a grammar

Add a corpus case for every fix, commit the regenerated `src/` with it, and never rewrite `main`. Tool versions and CI
are identical across grammars: change CI in `grammar-grove/.github`, not in one repository.
