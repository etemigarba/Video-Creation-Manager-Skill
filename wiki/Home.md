# Video Creation Manager Wiki

Welcome to the wiki for **Video Creation Manager**, an Agent Skill that selects, orders, and invokes the right installed video-creation skills for a brief, script, and attachments — and checks the result before delivery.

The manager acts as a production lead across seven phases: intake, brand and brief, skill selection, gap check, production, post-production, and quality gate. It orchestrates existing skills rather than reimplementing them.

## Wiki pages

- [Installation](Installation) — install the skill folder for Claude Code, Codex, or another Agent Skills client, and validate the selector.
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites) — required tools, Python 3 for the selector, optional services, licences, and secrets rules.
- [Usage](Usage) — explicit and automatic invocation, selector commands, and worked examples.
- [Architecture](Architecture) — components, data flow, the seven-phase workflow, and known limitations.
- [Troubleshooting](Troubleshooting) — installation, selector, dependency, and link problems with fixes.
- [Maintenance](Maintenance) — updating the registry and routing data, repackaging the archive, checking links, and publishing wiki pages.

## At a glance

| Item | Value |
|---|---|
| Skill name | `video-creation-manager` |
| Format | Agent Skills folder: `SKILL.md` plus `references/`, `assets/`, `scripts/` |
| Registered skills in the bundle | 62 unique skills from 81 source rows |
| Routing categories | 14 routes, 10 special cases, 8 tie-break rules |
| Known routing gap | Dedicated motion poster (gap check via `find-skills`) |
| Selector | Python 3 standard-library script; no `pip install` |
| Development year | 2026 |
| License | MIT — Copyright (c) 2026 Prof. Etemi Joshua Garba |
| Author | Prof. Etemi Joshua Garba |

## Quick start

1. Copy the repository's `skills/video-creation-manager/` folder into your agent's skills directory. See [Installation](Installation).
2. Validate with:

   ```bash
   python3 skills/video-creation-manager/scripts/select_skills.py --validate
   ```

   Expected result: `PASS: 62 skills, 14 routes, 10 special cases.`
3. Invoke `/video-creation-manager` with a brief in a slash-command client, or simply describe your video task and let a compatible host load the skill automatically. See [Usage](Usage).

## Important notes

- Only Video Creation Manager is bundled in this repository. The other 61 registered skills must be installed separately or proposed through `find-skills` and installed only with user approval.
- Python 3 is required for the selector script even though the bundle's own dependency table does not list it.
- The selector produces candidate rankings; the manager confirms the route, skill scope, and engine against each chosen skill's `SKILL.md`.

## License

This project is free and open source under the MIT License. Adoption, editing, and refactoring require no explicit permission beyond the license terms.
