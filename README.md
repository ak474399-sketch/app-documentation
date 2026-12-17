# App Documentation

A Codex skill for drafting product requirements and UI handoffs, tracing behavior to acceptance tests, and auditing two editions against 48 checks. Works with a brief or an existing web or mobile app. An agent authors the specification. The local CLI validates structured input and renders it without sending data to a service.

## Install and invoke

- Use [Codex](https://developers.openai.com/codex/cli/) for agent-assisted writing. Check with `codex --version` or open the desktop app. Download this repository as a ZIP, extract it and place the folder at `~/.agents/skills/app-documentation` with SKILL.md directly inside. Restart Codex and check the skills list.
- Alternatively install [Git](https://git-scm.com/downloads), verify `git --version`, then run `git clone https://github.com/ak474399-sketch/app-documentation.git ~/.agents/skills/app-documentation` into a new directory.
- Rendering and tests require [Python 3.9+](https://www.python.org/downloads/) with only its standard library. Verify `python3 --version`. On Windows substitute `py -3`. No Codex installation is needed for CLI-only use.
- Optional visual inspection: open index.html locally in a browser such as [Firefox](https://www.mozilla.org/firefox/new/) and check the navigation at desktop and phone widths.

Example prompt in Codex:

> $app-documentation Document the offline checklist described in my brief. Cover empty input and failed writes. Deliver a product and design guide with linked acceptance tests. Mark unverified states.

Provide target platforms, versions, audience, scope and authorized sources. For comparisons include the earlier edition and an independent evidence set. Keep private inputs and outputs outside this public repository.

## Minimal local run

From the extracted repository with fresh output paths:

```sh
python3 scripts/check.py
python3 scripts/docs.py build assets/example.json demo-guide
python3 scripts/docs.py freeze demo-guide demo-snapshot.json
```

Open demo-guide/index.html. The guide also contains Guide.md, source.json and CSV tables for acceptance, pages, components and evidence. The snapshot lists SHA-256 hashes. The included checklist is synthetic.

For a real project copy the example and follow [the schema](references/format.md). Add attachments before freezing. For an optional audit, supply human judgments for both editions using [the rubric](references/scoring.csv) and [audit rules](references/audit.md), then run:

```sh
python3 scripts/docs.py compare demo-guide demo-snapshot.json ratings.json demo-report
```

The report contains index.html and Scores.csv. The script verifies the frozen guide and calculates totals. It does not inspect an app, measure accessibility or certify releases. The self-test exercises comparison with synthetic ratings.
