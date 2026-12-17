---
name: app-documentation
description: Create, update or audit app product requirements, UI specifications, screen and component inventories, developer handoffs and acceptance matrices from a brief, screenshots, existing docs or web, Flutter, Android and iOS code. Use for independent drafting and evidence-based comparisons.
---
# App documentation

Version 1.0.0. Write in the user's language. Deliver product, design, combined, incremental or comparison documents as requested. This task does not authorize deployments, installation, purchases or production changes.

## Establish the baseline
Record users, audience, scope, exclusions, platforms, versions, source dates and expected detail. Inspect authorized local inputs first. Ask about gaps affecting behavior, costs, privacy or scope. Mark lesser gaps unresolved and proceed. Respect review stops.

- New product: start with user tasks and observable outcomes. Identify proposed defaults and wireframes explicitly.
- Existing product: index decisions as requirements, code as implementation, screenshots as individual states and test results as environment-specific observations. Document conflicts without assuming the latest timestamp settles them. Never infer runtime success from code.
- Comparison: lock the rubric and applicability first. Draft from independent sources and freeze before reading the baseline for scoring. Disclose any prior exposure, shared inputs or unequal access.
- Updates: retain stable IDs, record changed decisions and affected screens and tests, preserve the prior edition.

## Author and check
Apply references/coverage.md and references/design.md. Link rules R to page states P, components C, evidence E and tests T. Describe observable outcomes, rejection, repeated entry, failure and recovery. Do not inherit unapproved limits or billing terms. Exclude credentials, identifiers, signatures and user records.

Follow references/format.md and assets/example.json. The agent writes the content. Python checks references, renders files and computes totals. Use fresh paths from the skill root.

1. Run `python3 scripts/docs.py build input.json guide`. Add approved attachments. Verify links, images, downloads and interactions on wide and narrow screens.
2. Run `python3 scripts/docs.py freeze guide snapshot.json`. Keep the manifest outside the guide.
3. For comparisons follow references/audit.md and run `python3 scripts/docs.py compare guide snapshot.json ratings.json report`.
4. Trace one entry through completion and back, one control to its dimensions and states, and one failure to a recovery test. Report paths, scope, conflicts, missing evidence and checks not run. Verify archives after extraction. Fix failed inputs rather than reporting empty success.

Run python3 scripts/check.py for an isolated smoke test.
