# Architecture

## Design intent

Video Creation Manager is a production lead, not a renderer. It reads the brief, script, and attachments; chooses the smallest suitable set of installed skills; fills capability gaps through `find-skills` with approval; hands outputs forward; and checks deliverables against a measured quality gate.

Core rules:

1. Read all inputs before selecting skills.
2. Prefer the smallest suitable chain and installed skills.
3. Keep one rendering engine per composition.
4. Get approval before installing skills and before long or paid renders.
5. Measure what can be measured; never claim an unmeasured check passed.

## Components

| Component | Repository path | Purpose |
|---|---|---|
| Skill entry point | `skills/video-creation-manager/SKILL.md` | Name, description, inputs, seven-phase workflow, invocation rules, output contract, pitfalls. |
| Skill registry | `references/skill-registry.md` and `.json` | 62 unique skills from 81 data rows, grouped into 7 roles with slash commands, triggers, sources, and caveats. |
| Routing data | `references/routing-matrix.md` and `.json` | 14 routes, known gap, 10 special cases, 8 tie-breaks, detection keywords. |
| Dependencies | `references/dependencies.md` | Environment checks, per-skill dependencies and fallbacks, Remotion licence note, gap-install workflow. |
| Quality checklist | `references/quality-checklist.md` | Nine-section release gate with defaults and cited standards. |
| Plan template | `assets/production-plan-template.md` | Approval document for brief, inputs, skill chain, gap check, dependencies, approvals, quality targets, assumptions, deliverables. |
| Selector script | `scripts/select_skills.py` | Python 3 standard-library route ranker, trigger matcher, installer-folder scanner, and validator. |
| Archive | `dist/video-creation-manager.skill` | Byte-identical distributable ZIP of the skill folder. |

## Flow

```text
Brief + script + attachments
        │
        ▼
1. Intake ─► 2. Brand and brief ─► 3. Skill selection + production plan (approve)
                                           │
                                           ▼
                                   4. Gap check
                              (find-skills only with approval)
                                           │
                                           ▼
                                   5. Production
                                           │
                                           ▼
                                   6. Post-production
                                           │
                                           ▼
                                   7. Quality gate (measure, fix, recheck)
                                           │
                                           ▼
                 Master + requested formats + quality report + changelog
```

### Phase summary

| Phase | Key action | Gate or output |
|---|---|---|
| 1. Intake | Read brief, script, attachments; extract production spec; ask at most three high-impact questions. | Spec + assumptions. |
| 2. Brand and brief | Brand intake if missing; brief writing; reference-video analysis; optional grilling. | Brand pack and refined brief. |
| 3. Skill selection | Selector ranking, route classification, chain building, skill scope confirmation. | Completed production plan, approved. |
| 4. Gap check | Check installed skills and dependencies; search and vet missing capabilities. | Approved install or fallback. |
| 5. Production | Invoke chain in order, pass outputs forward, handle failures once then fallback. | Composition and master outputs. |
| 6. Post-production | Voice, music, captions, render, format exports. | Master render and requested formats. |
| 7. Quality gate | Check every checklist item; measure loudness, peak, resolution, frame rate, duration, codec. | Deliverables with measured quality report. |

## Selector

The selector accepts `--brief`, `--brief-file`, `--attachments`, `--check-installed`, `--skills-dir`, `--validate`, and `--json`.

It scores route keywords (weighted by phrase length), adds attachment filename signals, ranks the top routes, builds a candidate chain from required support → primary → delivery plus attachment-implied skills, matches registry trigger phrases, reports special cases, warns about known gaps and dependencies, and optionally reports which chain skills were not found locally.

`--validate` checks duplicate names, `unique_skills`, allowed roles, slash-command prefixes, registered references in routes and special cases, and presence of every skill in `skill-registry.md`. It does not cross-check every routing Markdown cell against JSON, so maintainers keep both copies aligned.

### Validation result on this release

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

## Invocation rules

- **Explicit:** user command wins; note conflicts in the plan.
- **Automatic:** route by matrix and trigger phrases when no skill is named.
- **Codex:** downstream skills marked "Codex: $ only" use `$skill-name`.
- **Entry points:** `/remotion-best-practices` before Remotion work; `/hyperframes` before HyperFrames work.

## Known limitations

- Selector rankings are heuristic; ties use route declaration order. A "cinematic documentary" brief can tie between two routes.
- Several engine fields say "confirm in its SKILL.md"; confirm the engine before rendering.
- Only the manager is bundled; 61 registered skills are external and not audited by this repository.
- Python 3 is required for the selector but omitted from the bundle's table.
- Quality standards and Remotion licences can change; verify cited sources before high-stakes delivery.

## Next steps

- [Usage](Usage)
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites)
- [Maintenance](Maintenance)
- [Home](Home)
