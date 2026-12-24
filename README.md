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
| [x]it! | [tree-sitter-xit](https://github.com/grammar-grove/tree-sitter-xit) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-xit?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-xit/releases) | [synaptiko/tree-sitter-xit](https://github.com/synaptiko/tree-sitter-xit) |
| ABL | [tree-sitter-abl](https://github.com/grammar-grove/tree-sitter-abl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-abl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-abl/releases) | [usagi-coffee/tree-sitter-abl](https://github.com/usagi-coffee/tree-sitter-abl) |
| ABNF | [tree-sitter-abnf](https://github.com/grammar-grove/tree-sitter-abnf) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-abnf?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-abnf/releases) | [jmitchell/tree-sitter-abnf](https://github.com/jmitchell/tree-sitter-abnf) |
| ActionScript | [tree-sitter-actionscript](https://github.com/grammar-grove/tree-sitter-actionscript) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-actionscript?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-actionscript/releases) | [Rileran/tree-sitter-actionscript](https://github.com/Rileran/tree-sitter-actionscript) |
| Agda | [tree-sitter-agda](https://github.com/grammar-grove/tree-sitter-agda) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-agda?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-agda/releases) | [tree-sitter/tree-sitter-agda](https://github.com/tree-sitter/tree-sitter-agda) |
| Aiken | [tree-sitter-aiken](https://github.com/grammar-grove/tree-sitter-aiken) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-aiken?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-aiken/releases) | [aiken-lang/tree-sitter-aiken](https://github.com/aiken-lang/tree-sitter-aiken) |
| AsciiDoc | [tree-sitter-asciidoc](https://github.com/grammar-grove/tree-sitter-asciidoc) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-asciidoc?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-asciidoc/releases) | [cathaysia/tree-sitter-asciidoc](https://github.com/cathaysia/tree-sitter-asciidoc) |
| BAML | [tree-sitter-baml](https://github.com/grammar-grove/tree-sitter-baml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-baml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-baml/releases) | [BoundaryML/baml](https://github.com/BoundaryML/baml) |
| Bash | [tree-sitter-bash](https://github.com/grammar-grove/tree-sitter-bash) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-bash?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-bash/releases) | [tree-sitter/tree-sitter-bash](https://github.com/tree-sitter/tree-sitter-bash) |
| Beancount | [tree-sitter-beancount](https://github.com/grammar-grove/tree-sitter-beancount) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-beancount?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-beancount/releases) | [polarmutex/tree-sitter-beancount](https://github.com/polarmutex/tree-sitter-beancount) |
| Bicep | [tree-sitter-bicep](https://github.com/grammar-grove/tree-sitter-bicep) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-bicep?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-bicep/releases) | [tree-sitter-grammars/tree-sitter-bicep](https://github.com/tree-sitter-grammars/tree-sitter-bicep) |
| C | [tree-sitter-c](https://github.com/grammar-grove/tree-sitter-c) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-c?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-c/releases) | [tree-sitter/tree-sitter-c](https://github.com/tree-sitter/tree-sitter-c) |
| Crystal | [tree-sitter-crystal](https://github.com/grammar-grove/tree-sitter-crystal) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-crystal?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-crystal/releases) | [keidax/tree-sitter-crystal](https://github.com/keidax/tree-sitter-crystal) |
| Djot | [tree-sitter-djot](https://github.com/grammar-grove/tree-sitter-djot) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-djot?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-djot/releases) | [treeman/tree-sitter-djot](https://codeberg.org/treeman/tree-sitter-djot) |
| Dockerfile | [tree-sitter-dockerfile](https://github.com/grammar-grove/tree-sitter-dockerfile) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-dockerfile?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-dockerfile/releases) | [camdencheek/tree-sitter-dockerfile](https://github.com/camdencheek/tree-sitter-dockerfile) |
| EBNF | [tree-sitter-ebnf](https://github.com/grammar-grove/tree-sitter-ebnf) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-ebnf?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-ebnf/releases) | [RubixDev/ebnf](https://github.com/RubixDev/ebnf) |
| EEx | [tree-sitter-eex](https://github.com/grammar-grove/tree-sitter-eex) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-eex?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-eex/releases) | [connorlay/tree-sitter-eex](https://github.com/connorlay/tree-sitter-eex) |
| FlatBuffers | [tree-sitter-flatbuffers](https://github.com/grammar-grove/tree-sitter-flatbuffers) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-flatbuffers?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-flatbuffers/releases) | [yuanchenxi95/tree-sitter-flatbuffers](https://github.com/yuanchenxi95/tree-sitter-flatbuffers) |
| Fluent | [tree-sitter-fluent](https://github.com/grammar-grove/tree-sitter-fluent) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-fluent?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-fluent/releases) | [tree-sitter/tree-sitter-fluent](https://github.com/tree-sitter/tree-sitter-fluent) |
| Git commit message | [tree-sitter-gitcommit](https://github.com/grammar-grove/tree-sitter-gitcommit) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-gitcommit?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-gitcommit/releases) | [gbprod/tree-sitter-gitcommit](https://github.com/gbprod/tree-sitter-gitcommit) |
| Gitignore | [tree-sitter-gitignore](https://github.com/grammar-grove/tree-sitter-gitignore) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-gitignore?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-gitignore/releases) | [shunsambongi/tree-sitter-gitignore](https://github.com/shunsambongi/tree-sitter-gitignore) |
| GN | [tree-sitter-gn](https://github.com/grammar-grove/tree-sitter-gn) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-gn?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-gn/releases) | [tree-sitter-grammars/tree-sitter-gn](https://github.com/tree-sitter-grammars/tree-sitter-gn) |
| Go templates | [tree-sitter-gotmpl](https://github.com/grammar-grove/tree-sitter-gotmpl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-gotmpl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-gotmpl/releases) | [ngalaiko/tree-sitter-go-template](https://github.com/ngalaiko/tree-sitter-go-template) |
| Grafana Alloy | [tree-sitter-alloy](https://github.com/grammar-grove/tree-sitter-alloy) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-alloy?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-alloy/releases) | [mattsre/tree-sitter-alloy](https://github.com/mattsre/tree-sitter-alloy) |
| GraphQL | [tree-sitter-graphql](https://github.com/grammar-grove/tree-sitter-graphql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-graphql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-graphql/releases) | [bkegley/tree-sitter-graphql](https://github.com/bkegley/tree-sitter-graphql) |
| Hack | [tree-sitter-hack](https://github.com/grammar-grove/tree-sitter-hack) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-hack?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-hack/releases) | [slackhq/tree-sitter-hack](https://github.com/slackhq/tree-sitter-hack) |
| Haskell Persistent | [tree-sitter-haskell-persistent](https://github.com/grammar-grove/tree-sitter-haskell-persistent) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-haskell-persistent?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-haskell-persistent/releases) | [MercuryTechnologies/tree-sitter-haskell-persistent](https://github.com/MercuryTechnologies/tree-sitter-haskell-persistent) |
| Hjson | [tree-sitter-hjson](https://github.com/grammar-grove/tree-sitter-hjson) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-hjson?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-hjson/releases) | [winston0410/tree-sitter-hjson](https://github.com/winston0410/tree-sitter-hjson) |
| Hoon | [tree-sitter-hoon](https://github.com/grammar-grove/tree-sitter-hoon) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-hoon?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-hoon/releases) | [urbit-pilled/tree-sitter-hoon](https://github.com/urbit-pilled/tree-sitter-hoon) |
| Jinja2 | [tree-sitter-jinja2](https://github.com/grammar-grove/tree-sitter-jinja2) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-jinja2?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-jinja2/releases) | [Goldziher/tree-sitter-jinja2](https://github.com/Goldziher/tree-sitter-jinja2) |
| Jsonnet | [tree-sitter-jsonnet](https://github.com/grammar-grove/tree-sitter-jsonnet) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-jsonnet?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-jsonnet/releases) | [sourcegraph/tree-sitter-jsonnet](https://github.com/sourcegraph/tree-sitter-jsonnet) |
| Kconfig | [tree-sitter-kconfig](https://github.com/grammar-grove/tree-sitter-kconfig) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-kconfig?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-kconfig/releases) | [tree-sitter-grammars/tree-sitter-kconfig](https://github.com/tree-sitter-grammars/tree-sitter-kconfig) |
| Koka | [tree-sitter-koka](https://github.com/grammar-grove/tree-sitter-koka) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-koka?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-koka/releases) | [koka-community/tree-sitter-koka](https://github.com/koka-community/tree-sitter-koka) |
| Koto | [tree-sitter-koto](https://github.com/grammar-grove/tree-sitter-koto) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-koto?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-koto/releases) | [koto-lang/tree-sitter-koto](https://github.com/koto-lang/tree-sitter-koto) |
| Laravel Blade | [tree-sitter-blade](https://github.com/grammar-grove/tree-sitter-blade) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-blade?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-blade/releases) | [EmranMR/tree-sitter-blade](https://github.com/EmranMR/tree-sitter-blade) |
| Less | [tree-sitter-less](https://github.com/grammar-grove/tree-sitter-less) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-less?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-less/releases) | [rhino1998/tree-sitter-less](https://github.com/rhino1998/tree-sitter-less) |
| Linker Script | [tree-sitter-linkerscript](https://github.com/grammar-grove/tree-sitter-linkerscript) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-linkerscript?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-linkerscript/releases) | [tree-sitter-grammars/tree-sitter-linkerscript](https://github.com/tree-sitter-grammars/tree-sitter-linkerscript) |
| Lua patterns | [tree-sitter-luap](https://github.com/grammar-grove/tree-sitter-luap) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-luap?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-luap/releases) | [tree-sitter-grammars/tree-sitter-luap](https://github.com/tree-sitter-grammars/tree-sitter-luap) |
| Luau | [tree-sitter-luau](https://github.com/grammar-grove/tree-sitter-luau) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-luau?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-luau/releases) | [tree-sitter-grammars/tree-sitter-luau](https://github.com/tree-sitter-grammars/tree-sitter-luau) |
| Make | [tree-sitter-make](https://github.com/grammar-grove/tree-sitter-make) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-make?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-make/releases) | [alemuller/tree-sitter-make](https://github.com/alemuller/tree-sitter-make) |
| Mermaid | [tree-sitter-mermaid](https://github.com/grammar-grove/tree-sitter-mermaid) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-mermaid?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-mermaid/releases) | [monaqa/tree-sitter-mermaid](https://github.com/monaqa/tree-sitter-mermaid) |
| Mojo | [tree-sitter-mojo](https://github.com/grammar-grove/tree-sitter-mojo) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-mojo?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-mojo/releases) | [HerringtonDarkholme/tree-sitter-mojo](https://github.com/HerringtonDarkholme/tree-sitter-mojo) |
| Motoko | [tree-sitter-motoko](https://github.com/grammar-grove/tree-sitter-motoko) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-motoko?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-motoko/releases) | [polychromatist/tree-sitter-motoko](https://github.com/polychromatist/tree-sitter-motoko) |
| NASM | [tree-sitter-nasm](https://github.com/grammar-grove/tree-sitter-nasm) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-nasm?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-nasm/releases) | [naclsn/tree-sitter-nasm](https://github.com/naclsn/tree-sitter-nasm) |
| Nim | [tree-sitter-nim](https://github.com/grammar-grove/tree-sitter-nim) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-nim?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-nim/releases) | [aMOPel/tree-sitter-nim](https://github.com/aMOPel/tree-sitter-nim) |
| Norg | [tree-sitter-norg](https://github.com/grammar-grove/tree-sitter-norg) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-norg?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-norg/releases) | [nvim-neorg/tree-sitter-norg](https://github.com/nvim-neorg/tree-sitter-norg) |
| NQC | [tree-sitter-nqc](https://github.com/grammar-grove/tree-sitter-nqc) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-nqc?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-nqc/releases) | [tree-sitter-grammars/tree-sitter-nqc](https://github.com/tree-sitter-grammars/tree-sitter-nqc) |
| OpenSCAD | [tree-sitter-openscad](https://github.com/grammar-grove/tree-sitter-openscad) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-openscad?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-openscad/releases) | [bollian/tree-sitter-openscad](https://github.com/bollian/tree-sitter-openscad) |
| Org | [tree-sitter-org](https://github.com/grammar-grove/tree-sitter-org) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-org?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-org/releases) | [emiasims/tree-sitter-org](https://github.com/emiasims/tree-sitter-org) |
| Perl | [tree-sitter-perl](https://github.com/grammar-grove/tree-sitter-perl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-perl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-perl/releases) | [tree-sitter-perl/tree-sitter-perl](https://github.com/tree-sitter-perl/tree-sitter-perl) |
| PlantUML | [tree-sitter-plantuml](https://github.com/grammar-grove/tree-sitter-plantuml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-plantuml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-plantuml/releases) | [Decodetalkers/tree_sitter_plantuml](https://github.com/Decodetalkers/tree_sitter_plantuml) |
| PostScript | [tree-sitter-postscript](https://github.com/grammar-grove/tree-sitter-postscript) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-postscript?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-postscript/releases) | [smoeding/tree-sitter-postscript](https://github.com/smoeding/tree-sitter-postscript) |
| Promela | [tree-sitter-promela](https://github.com/grammar-grove/tree-sitter-promela) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-promela?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-promela/releases) | [siraben/tree-sitter-promela](https://github.com/siraben/tree-sitter-promela) |
| ProVerif | [tree-sitter-proverif](https://github.com/grammar-grove/tree-sitter-proverif) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-proverif?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-proverif/releases) | [maribu/tree-sitter-proverif](https://codeberg.org/maribu/tree-sitter-proverif) |
| PRQL | [tree-sitter-prql](https://github.com/grammar-grove/tree-sitter-prql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-prql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-prql/releases) | [PRQL/tree-sitter-prql](https://github.com/PRQL/tree-sitter-prql) |
| Puppet | [tree-sitter-puppet](https://github.com/grammar-grove/tree-sitter-puppet) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-puppet?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-puppet/releases) | [tree-sitter-grammars/tree-sitter-puppet](https://github.com/tree-sitter-grammars/tree-sitter-puppet) |
| re2c | [tree-sitter-re2c](https://github.com/grammar-grove/tree-sitter-re2c) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-re2c?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-re2c/releases) | [tree-sitter-grammars/tree-sitter-re2c](https://github.com/tree-sitter-grammars/tree-sitter-re2c) |
| Reason | [tree-sitter-reason](https://github.com/grammar-grove/tree-sitter-reason) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-reason?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-reason/releases) | [danielo515/tree-sitter-reason](https://github.com/danielo515/tree-sitter-reason) |
| RON | [tree-sitter-ron](https://github.com/grammar-grove/tree-sitter-ron) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-ron?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-ron/releases) | [tree-sitter-grammars/tree-sitter-ron](https://github.com/tree-sitter-grammars/tree-sitter-ron) |
| SCSS | [tree-sitter-scss](https://github.com/grammar-grove/tree-sitter-scss) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-scss?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-scss/releases) | [tree-sitter-grammars/tree-sitter-scss](https://github.com/tree-sitter-grammars/tree-sitter-scss) |
| Snakemake | [tree-sitter-snakemake](https://github.com/grammar-grove/tree-sitter-snakemake) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-snakemake?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-snakemake/releases) | [osthomas/tree-sitter-snakemake](https://github.com/osthomas/tree-sitter-snakemake) |
| SQL | [tree-sitter-sql](https://github.com/grammar-grove/tree-sitter-sql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-sql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-sql/releases) | [DerekStride/tree-sitter-sql](https://github.com/DerekStride/tree-sitter-sql) |
| Squirrel | [tree-sitter-squirrel](https://github.com/grammar-grove/tree-sitter-squirrel) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-squirrel?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-squirrel/releases) | [tree-sitter-grammars/tree-sitter-squirrel](https://github.com/tree-sitter-grammars/tree-sitter-squirrel) |
| Standard ML | [tree-sitter-sml](https://github.com/grammar-grove/tree-sitter-sml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-sml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-sml/releases) | [MatthewFluet/tree-sitter-sml](https://github.com/MatthewFluet/tree-sitter-sml) |
| SystemRDL | [tree-sitter-systemrdl](https://github.com/grammar-grove/tree-sitter-systemrdl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-systemrdl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-systemrdl/releases) | [SystemRDL/tree-sitter-systemrdl](https://github.com/SystemRDL/tree-sitter-systemrdl) |
| SystemTap | [tree-sitter-systemtap](https://github.com/grammar-grove/tree-sitter-systemtap) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-systemtap?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-systemtap/releases) | [ok-ryoko/tree-sitter-systemtap](https://github.com/ok-ryoko/tree-sitter-systemtap) |
| T-SQL | [tree-sitter-tsql](https://github.com/grammar-grove/tree-sitter-tsql) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-tsql?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-tsql/releases) | [Crary-Systems/tree-sitter-tsql](https://github.com/Crary-Systems/tree-sitter-tsql) |
| TLA+ | [tree-sitter-tlaplus](https://github.com/grammar-grove/tree-sitter-tlaplus) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-tlaplus?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-tlaplus/releases) | [tlaplus-community/tree-sitter-tlaplus](https://github.com/tlaplus-community/tree-sitter-tlaplus) |
| tmux | [tree-sitter-tmux](https://github.com/grammar-grove/tree-sitter-tmux) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-tmux?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-tmux/releases) | [Freed-Wu/tree-sitter-tmux](https://github.com/Freed-Wu/tree-sitter-tmux) |
| TOML | [tree-sitter-toml](https://github.com/grammar-grove/tree-sitter-toml) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-toml?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-toml/releases) | [tree-sitter-grammars/tree-sitter-toml](https://github.com/tree-sitter-grammars/tree-sitter-toml) |
| Typst | [tree-sitter-typst](https://github.com/grammar-grove/tree-sitter-typst) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-typst?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-typst/releases) | [uben0/tree-sitter-typst](https://github.com/uben0/tree-sitter-typst) |
| V | [tree-sitter-v](https://github.com/grammar-grove/tree-sitter-v) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-v?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-v/releases) | [nedpals/tree-sitter-v](https://github.com/nedpals/tree-sitter-v) |
| Vala | [tree-sitter-vala](https://github.com/grammar-grove/tree-sitter-vala) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-vala?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-vala/releases) | [matbme/tree-sitter-vala](https://github.com/matbme/tree-sitter-vala) |
| Verilog | [tree-sitter-verilog](https://github.com/grammar-grove/tree-sitter-verilog) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-verilog?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-verilog/releases) | [gmlarumbe/tree-sitter-systemverilog](https://github.com/gmlarumbe/tree-sitter-systemverilog) |
| WGSL | [tree-sitter-wgsl](https://github.com/grammar-grove/tree-sitter-wgsl) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-wgsl?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-wgsl/releases) | [szebniok/tree-sitter-wgsl](https://github.com/szebniok/tree-sitter-wgsl) |
| Wolfram | [tree-sitter-wolfram](https://github.com/grammar-grove/tree-sitter-wolfram) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-wolfram?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-wolfram/releases) | [LumaKernel/tree-sitter-wolfram](https://github.com/LumaKernel/tree-sitter-wolfram) |
| x86 assembly | [tree-sitter-x86asm](https://github.com/grammar-grove/tree-sitter-x86asm) | [![release](https://img.shields.io/github/v/release/grammar-grove/tree-sitter-x86asm?label=&color=1f2a44)](https://github.com/grammar-grove/tree-sitter-x86asm/releases) | [bearcove/tree-sitter-x86asm](https://github.com/bearcove/tree-sitter-x86asm) |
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
