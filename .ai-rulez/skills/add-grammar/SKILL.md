---
type: Playbook
title: Add Grammar
description: Fork a new tree-sitter grammar into Grammar Grove. Use when a grammar-request or "fork <language>" issue is taken up, or a new grammar must be maintained here.
x-ai-rulez:
  kind: skill
  id: add-grammar
  metadata:
    priority: medium
    name: add-grammar
---

# Add Grammar

## License

Check `LICENSE` and every source file for its own terms, the scanner and helpers included (search for `license`, `stackoverflow`, `adapted from`, `copied from`). Stop if the license is not on the accepted list in the
`grammar-maintenance` rule. We cannot relicense code others hold the copyright to:

| Upstream license | `LICENSE` | Also keep | `metadata.license` |
|------------------|-----------|-----------|--------------------|
| MIT | MIT text, upstream copyright lines, then ours | nothing | `MIT` |
| A choice including MIT | the same | the other license file (dual licensing) | unchanged |
| 0BSD, Unlicense, CC0-1.0 | MIT, ours | nothing | `MIT` |
| Apache-2.0, BSD, ISC | MIT for our changes | `LICENSE-<SPDX id>` and `NOTICE`, unchanged | both, `Apache-2.0 AND MIT` |

Our line is `Copyright (c) <year> Grammar Grove contributors`. Code or queries carried from another project keep
that project's copyright line too. With more than one license, the README says what covers
what.

## Steps

1. `gh repo fork <owner>/<repo> --org grammar-grove --clone=false`.
2. Detach: repository Settings, Danger Zone, "Leave fork network". Irreversible, and `gh` has no command for it, so ask
   the user first. `gh api repos/grammar-grove/<repo> --jq .fork` must print `false`. Then reset Actions or pushes may
   be ignored: `gh api -X PUT repos/grammar-grove/<repo>/actions/permissions -F enabled=false`, then `-F enabled=true`.
3. Rename the default branch to `main`.
4. Merge open upstream pull requests (below).
5. Remove everything that is not the grammar, including the whole previous `.github/`. Keep `package.json` only if
   `grammar.js` needs it (ES modules), and a script only if CI or a consumer runs it.
6. Copy `mise.toml`, `mise.lock`, `toolchains.toml`, `poly.toml`, `.gitignore`, `.gitattributes`, `.editorconfig`,
   the CI workflow and `README.md` from `tree-sitter-c`, then adapt the README. Write `LICENSE` as above and
   set `metadata.version` higher than upstream's version and every existing tag.
7. `mise run format`, `mise run lint`, `mise run test`, commit, `mise run verify`.
8. Issues on, wiki and projects off, labels `bug`, `grammar-request`, `upstream-sync` only.
9. Register in the polyrepo: `repos.txt`, `upstreams.toml`, the `poly.toml` discovery excludes, the README table, and
   `dot-github/profile/README.md`.

## Upstream pull requests

1. `gh pr list -R <owner>/<repo> --state open --limit 200`.
2. Read each diff before running anything from it: `tree-sitter generate` executes `grammar.js` as JavaScript and
   compiles `scanner.c`. Skip pull requests that only touch bindings, packaging or CI, and ones you cannot justify.
3. Merge with the authors' commits intact, never squashed, rebased or retyped:
   `git fetch https://github.com/<owner>/<repo>.git pull/<number>/head`, then
   `git merge --no-ff FETCH_HEAD -m "merge: upstream #<number>, <title>"`.
4. Take either side of `src/` conflicts and regenerate, add a corpus case if there is none, run `mise run test`.
   Abandon a merge whose failures you cannot fix or that regresses input which parsed before; try a few realistic
   samples, since upstream corpora often miss it. Unreviewed upstream pull requests need the most care.
5. Record the numbers in `merged_prs` for the grammar in `upstreams.toml`.
