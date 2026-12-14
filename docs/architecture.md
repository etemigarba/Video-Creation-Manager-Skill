# Architecture and Workflow

## Purpose

Video Creation Manager is a production-lead skill. It converts a video brief, optional script, and attachments into an approved production plan and then coordinates installed video-creation skills through delivery and quality assurance. It orchestrates; it does not reimplement rendering, animation, or media processing that a specialised skill already provides.

Source of truth: [`skills/video-creation-manager/SKILL.md`](../skills/video-creation-manager/SKILL.md).

## Design principles

1. **Read before deciding.** The full brief, script, and every attachment are examined before any skill is selected.
2. **Smallest suitable chain.** Choose the fewest skills that achieve an enterprise-grade result; prefer installed skills over new installs.
3. **One rendering engine per composition.** Do not mix Remotion and HyperFrames in one composition; convert only on request.
4. **Explicit hand-offs.** Outputs pass forward as brand pack → brief → script → scene plan → composition → render.
5. **Approval gates.** The production plan, and storyboard or animatic where required, are approved before long or paid renders.
6. **Measured quality.** Checks that can be measured (loudness, true peak, resolution, frame rate, duration, codec) are measured rather than assumed.
7. **No hidden installs.** Missing capabilities are proposed with their source; installation happens only after user approval.

## Components

| Component | Location | Role |
|---|---|---|
| Skill entry point | [`SKILL.md`](../skills/video-creation-manager/SKILL.md) | Frontmatter with name and description; purpose, inputs, seven-phase workflow, invocation rules, output contract, and pitfalls. |
| Skill registry (Markdown) | [`references/skill-registry.md`](../skills/video-creation-manager/references/skill-registry.md) | 62 unique skills grouped by role, with slash command, trigger phrases, source, and dependency/caveat notes. |
| Skill registry (JSON) | [`references/skill-registry.json`](../skills/video-creation-manager/references/skill-registry.json) | Machine-readable registry consumed by `select_skills.py`; records `unique_skills` = 62 and `data_rows` = 81. |
| Routing matrix (Markdown) | [`references/routing-matrix.md`](../skills/video-creation-manager/references/routing-matrix.md) | 14 video-type routes with primary producer, engine, required/optional support, delivery, plus known gaps, 10 special cases, 8 tie-break rules, and detection keywords. |
| Routing data (JSON) | [`references/routing.json`](../skills/video-creation-manager/references/routing.json) | Machine-readable routes and special cases consumed by the selector. |
| Dependencies and fallbacks | [`references/dependencies.md`](../skills/video-creation-manager/references/dependencies.md) | Environment checks, per-skill dependencies and caveats, Remotion licence note, and the `find-skills` gap-install workflow. |
| Quality checklist | [`references/quality-checklist.md`](../skills/video-creation-manager/references/quality-checklist.md) | Nine-section release gate with defaults and cited standards for story, safe areas, brand, motion safety, captions, audio, technical delivery, licensing, and handover. |
| Production plan template | [`assets/production-plan-template.md`](../skills/video-creation-manager/assets/production-plan-template.md) | Nine-section plan shown for approval: brief as understood, inputs, skill chain, gap check, dependencies, approval points, quality targets, assumptions, and deliverables. |
| Selector script | [`scripts/select_skills.py`](../skills/video-creation-manager/scripts/select_skills.py) | Python 3 standard-library CLI that ranks routes, builds a candidate chain, matches triggers, reports special cases and warnings, checks installed folders, and validates registry/routing consistency. |
| Distributable archive | [`dist/video-creation-manager.skill`](../dist/video-creation-manager.skill) | Byte-identical ZIP archive of the skill folder for distribution. |

## End-to-end flow

```text
Brief + script + attachments + constraints
                  │
                  ▼
        Phase 1: Intake and spec extraction
                  │
                  ▼
        Phase 2: Brand pack and brief refinement
                  │
                  ▼
        Phase 3: Skill selection
          ├─ optional: select_skills.py ranking
          ├─ routing matrix, tie-breaks, special cases
          ├─ confirm chosen skills' SKILL.md
          └─ fill production-plan-template.md ──► user approval
                  │
                  ▼
        Phase 4: Gap check and dependencies
          ├─ installed skills + environment checks
          ├─ find-skills search, vet, propose, approve, install
          └─ register new capability and re-validate
                  │
                  ▼
        Phase 5: Production (invoke approved chain in order)
                  │
                  ▼
        Phase 6: Post-production (audio, captions, render, formats)
                  │
                  ▼
        Phase 7: Quality gate (measure, fix, recheck)
                  │
                  ▼
Master render + requested formats + measured quality report + skill changelog
```

## The seven phases

1. **Intake.** Read the brief, full script, and all attachments. Extract video type, duration, aspect ratios, platforms, audience, tone, language, brand assets, voice-over mode, music, captions, and deadline. Ask at most three questions in one message and only where the answer changes the chain or cost; fill remaining gaps with documented defaults and assumptions.
2. **Brand and brief.** Run `/brand-intake` when no brand pack exists for the brand; sharpen rough briefs with `/motion-brief-writer`; use `/reference-to-motion`, `/reverse-any-video`, or `/style-sampling` for reference video work; offer `/grilling` for high-stakes or vague briefs. `/grill-me` runs only when the user types it.
3. **Skill selection.** Run the selector when a shell is available, classify the type using the routing matrix, build the chain in order (intake/support → primary producer → engine → effects/media → delivery), apply tie-break rules, confirm third-party scope against each chosen `SKILL.md`, and complete the production plan with one line of reasoning per skill.
4. **Gap check.** Confirm installation and dependencies. For missing capabilities or known gaps, use `/find-skills`: search with two or three phrasings, vet owner/repository/installs/last update/`SKILL.md`, propose one or two options, install only with approval, configure, test minimally, and update the registry/routing files. Missing dependencies trigger a warning and fallback offer before continuing.
5. **Production.** Obtain plan approval, and storyboard/animatic approval for renders longer than about 60 seconds or involving paid services. Invoke the chain in order using explicit slash commands where named, otherwise automatically. Pass outputs forward explicitly. On failure, diagnose and retry once, then switch to the documented fallback and tell the user.
6. **Post-production.** Add voice-over and music with `/media-use`, captions with `/remotion-captions` or the producer's caption step, render with the chosen engine, and create requested formats with `/reel-export` and `/ffmpeg-skill`.
7. **Quality gate.** Evaluate every checklist item as Pass, Fail (with measured value), or N/A (with reason). Measure loudness, true peak, resolution, frame rate, duration, and codec with ffmpeg/ffprobe. Fix failures and recheck before delivery.

## Selector architecture

`select_skills.py` is a local, read-only helper with no third-party Python dependencies.

| Flag | Effect |
|---|---|
| `--brief "text"` | Adds brief text to the scoring input. |
| `--brief-file path` | Appends text from a brief or script file (read with UTF-8 and ignored decode errors). |
| `--attachments names...` | Scores attachment filename/URL signals and adds implied skills to the candidate chain. |
| `--check-installed` | Scans default skill folders plus `--skills-dir` values and reports chain skills not found locally. |
| `--skills-dir paths...` | Adds extra skill folders to the installation scan. |
| `--validate` | Checks registry/routing consistency and exits with status 0 on pass or 1 on failure. |
| `--json` | Prints the result as JSON instead of human-readable text. |

**Default scanned skill folders** (from the script):

- `~/.claude/skills`
- `./.claude/skills`
- `~/.agents/skills`
- `./.agents/skills`
- `~/.codex/skills`

**Ranking logic.** The script normalises text, counts detected route keywords (weighted by word count), adds attachment signals that hint at a video type, ranks routes, and builds a candidate chain from the top route's required support, primary producer, and delivery skills, followed by attachment-implied skills. It also matches trigger phrases, reports special cases, warns about known gaps and declared dependencies, and optionally lists missing local skills.

**Validation invariants.** `--validate` checks for duplicate skill names, the `unique_skills` count, allowed role values, slash-command prefixes, routes referencing only registered skills, special cases referencing only registered skills, and every registered skill appearing in `skill-registry.md`. It does not currently compare every Markdown routing cell with JSON; maintainers must keep both files synchronised manually.

**In-memory verification results for this release** (2026-12-14):

- `--validate` equivalent: `PASS: 62 skills, 14 routes, 10 special cases.`
- Registry/routing parity checks: 62 Markdown rows match 62 JSON entries; all 14 route rows, 14 keyword sets, 10 special cases, and 8 tie-break rules match.
- Attachment and trigger behaviour was exercised in memory; see [`usage.md`](usage.md) for commands and examples.

## Invocation rules

- **Explicit:** a user-typed slash command wins even if the routing matrix would pick another skill; conflicts are noted in the plan.
- **Automatic:** when no skill is named, the manager chooses by the routing matrix and registry trigger phrases.
- **Codex:** skills marked "Codex: $ only" use `$skill-name` invocation; elsewhere the slash command is used when installed, with fallbacks when not.
- **Entry points:** read `/remotion-best-practices` before Remotion work and `/hyperframes` before HyperFrames work.

## Known architectural limitations

- The selector is a heuristic starting point; it does not read attachments, understand images, or replace the manager's judgement.
- Ties are resolved by route declaration order in the JSON file, which can select a neighbouring type when a brief mixes categories.
- Several route engine fields say "confirm in its SKILL.md"; the selector still emits default delivery skills as candidates, so the manager must confirm the engine before rendering.
- External skills are outside this package and may change scope, dependencies, or availability.
- Python 3 is required for the selector but is not listed in the bundled environment-check table; see [`dependencies.md`](dependencies.md).

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Dependencies and prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Maintenance](maintenance.md)
- [Link verification report](link-verification.md)
