# Usage

## Invoking the manager

### Explicit invocation

In a client that supports slash-command skills (for example Claude Code, once the skill is installed), type `/video-creation-manager` followed by the request:

```text
/video-creation-manager Plan a 45-second product launch film for our analytics app.
Attached: logo.svg, brand-guide.pdf, and script.docx.
Targets: YouTube 16:9 and a 9:16 reel.
```

In Codex, select the skill through `/skills` or a `$` mention per the Codex documentation, then send the request. The canonical command name in the skill is `/video-creation-manager`. Downstream skills that the registry marks "Codex: $ only" are invoked as `$skill-name` inside Codex.

### Automatic invocation

A compatible host can load the manager from its description when the user does not name a skill. Requests that describe a video, animation, ad, explainer, reel, flyer animation, title sequence, motion poster, or slide/pitch-deck video, or that attach a script, flyer, logo, deck, data file, or reference video, are intended triggers.

Example:

```text
Animate this conference flyer into a 15-second vertical event promo. Here is the flyer and our logo.
```

The host should load Video Creation Manager, which then chooses the production chain. If the user names a single tool for a simple clip edit (for example `/ffmpeg-skill`), the manager defers to that explicit command.

## Inputs the manager expects

| Input | Required | Examples |
|---|---|---|
| Brief | Yes | Video type, objective, duration, aspect ratios, platform, audience, tone, language, deadline, budget constraints. |
| Script | Optional | Voice-over copy or on-screen text; if absent, a brief-writing skill may draft one. |
| Attachments | Optional | Logos, brand guides, flyers, images, Figma links, slide decks, CSV/XLSX/chart data, reference videos, caption files, URLs. |
| Constraints | Optional | Aspect ratios, delivery date, synthetic voice policy, music preferences, paid-service budget. |

The manager asks at most three clarifying questions in one message and only about items that change the skill chain or cost. Everything else is filled from documented defaults and listed as an assumption in the production plan.

## What the manager produces

1. A production plan completed from [`production-plan-template.md`](../skills/video-creation-manager/assets/production-plan-template.md), approved before production.
2. Progress notes at approval points, failures, and gap installs only.
3. Final deliverables: master render plus requested formats, named `<project>_<type>_<aspect>_<duration>s_v<NN>.<ext>`, and caption files where applicable.
4. A quality report with a Pass/Fail/N/A line and measured value for each checklist item.
5. A changelog of installed skills or registry entries changed.

Actual rendering depends on the chosen downstream skills, tools, media, and accounts; this repository supplies the orchestration layer only.

## Using the selector script

The selector is optional assistance for Phase 3. It needs Python 3 (standard library only).

### Validate the registry and routing data

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --validate
```

Verified output on this release:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

### Rank a brief and propose a candidate chain

```bash
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png
```

Captured output on this release:

```text
Video type candidates:
    6  Product launch  (product launch, launch video)

Engine: Engine used by launch-video (confirm in its SKILL.md)
Candidate chain:
  1. /brand-intake                [intake/support]
  2. /media-use                   [intake/support]
  3. /launch-video                [primary]
  4. /remotion-render             [delivery]
  5. /reel-export                 [delivery]
  6. /ffmpeg-skill                [delivery]
Optional: apple-launch-film, saas-animation, video-shotcraft, title-sequence-3d, remotion-captions

Trigger-phrase matches: launch-video (1.0), saas-animation (0.75), video-shotcraft (0.5)

Warnings:
  - remotion-render: check Node.js + Remotion; Remotion licence check (see references/dependencies.md)
  - ffmpeg-skill: check ffmpeg binary; edits files in place (see references/dependencies.md)
```

This is a candidate chain. For example, the engine entry says "confirm in its SKILL.md", so the manager must read the primary producer's instructions before fixing the engine and rendering steps.

### More selector options

```bash
# Read a brief or script from a file
python3 skills/video-creation-manager/scripts/select_skills.py --brief-file brief.txt

# Check which candidate skills are installed
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Animate this flyer for our event" \
  --attachments conference_flyer.png \
  --check-installed \
  --skills-dir "$HOME/.claude/skills"

# Machine-readable JSON
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a Vox-style explainer about climate change" \
  --json

# Help
python3 skills/video-creation-manager/scripts/select_skills.py --help
```

Use `python` instead of `python3` on Windows systems where only `python` is available.

### Scanned skill folders

`--check-installed` scans these folders plus any passed with `--skills-dir`:

- `~/.claude/skills`
- `./.claude/skills`
- `~/.agents/skills`
- `./.agents/skills`
- `~/.codex/skills`

Installation paths verified against official docs are listed in [`installation.md`](installation.md). If no skill folders are found, the selector emits a warning asking for `--skills-dir`.

## Worked examples

### 1. Product launch film for YouTube and a vertical reel

**User request:** "Plan a 45-second product launch film for our analytics app. Attachments: logo, brand guide, script. Deliver 16:9 for YouTube and 9:16 for social."

**Manager behaviour:**

1. Intake extracts duration, formats, platforms, brand assets, and voice/music constraints.
2. Brand intake runs because no brand pack is supplied in the example.
3. The launch route selects `launch-video` as primary producer, with brand intake and media support depending on the matrix. If the brief asks for an Apple-style minimal film, `apple-launch-film` wins the tie-break; for a software launch needing an approved storyboard, `saas-animation` is preferred.
4. Engine and delivery skills are confirmed against the chosen producer's `SKILL.md`.
5. The plan is shown for approval before render; the final reel uses `reel-export` and finishing uses `ffmpeg-skill`.

### 2. Flyer animation

**User request:** "Animate this event flyer into a vertical promo; here is the flyer."

**Manager behaviour:** routes to Flyer animation with `flyer-animator` (V2, zoom tour) instead of `flyer-animator-v1` unless V1 is requested or V2 fails; adds brand intake if needed; finishes with reel and ffmpeg delivery skills.

### 3. Presentation or pitch-deck video

**User request:** "Turn this 6-slide deck into a webinar video."

**Manager behaviour:** routes to Presentation slides (video) with `slideshow` and the HyperFrames entry point, engine support, and HyperFrames CLI delivery. If the request mentions investors, fundraising, or "pitch deck", the Pitch deck video route applies and adds brand intake and media support requirements.

### 4. Missing capability — parallax motion poster

**User request:** "Make a parallax cinemagraph poster from this image."

**Manager behaviour:** the routing matrix marks Motion poster as a known gap; `loop-cover` is only a partial fit for looping covers. The manager searches with `find-skills` using alternative phrases, vets candidates, presents one or two options with source and install counts, and installs only after approval. It then updates the registry and routing files and re-runs `--validate`.

## Invocation rules

- **Explicit beats default:** if the user types a slash command, run that skill even if the matrix would choose another, and note the conflict in the plan.
- **Automatic only when no skill is named:** choose by routing matrix and registry trigger phrases.
- **One engine per composition:** do not mix Remotion and HyperFrames inside one composition.
- **Approval before installs and paid or long renders:** state the source of a proposed skill and get approval; get plan and storyboard approval before long or paid work.
- **Fallbacks before failure:** if a dependency is missing, warn and offer the documented fallback.

## Limitations to remember

- **Selector rankings are heuristic.** Keyword matching cannot understand every nuance. A brief containing "cinematic documentary" can tie between Cinematic film and Documentary; the route declared first wins in the script. The manager must confirm with the brief, routing matrix, and tie-break rules.
- **Some engine fields are unresolved in the data.** Entries such as "Engine used by launch-video (confirm in its SKILL.md)" require reading the selected skill before rendering.
- **External skills must exist or be installed.** Only the manager is bundled. Missing skills are reported by `--check-installed` only for skills found in the scanned folders.
- **Python omission in bundled docs.** Python 3 is required for the selector but is missing from the bundle's environment table; this repository lists it as a selector prerequisite.
- **No version field.** The skill does not declare a semantic version.

See [`troubleshooting.md`](troubleshooting.md) for recovery steps and [`architecture.md`](architecture.md) for the full workflow.

## Related documentation

- [Installation](installation.md)
- [Dependencies and prerequisites](dependencies.md)
- [Architecture and workflow](architecture.md)
- [Maintenance](maintenance.md)
- [Wiki: Usage](../wiki/Usage.md)
