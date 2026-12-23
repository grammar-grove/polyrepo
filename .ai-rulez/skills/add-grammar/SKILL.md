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

Follow [CONTRIBUTING.md](../../../CONTRIBUTING.md) in the polyrepo root, in order: license check, fork, detach, merge
open upstream pull requests, clean up, poly and CI, format and lint, settings, register, language pack.

Stop and ask the user before forking a license that is not on the accepted list, and before detaching (irreversible).
