# Usage

## Invoking the skill

**Explicitly:** in a slash-command client such as Claude Code, type `/video-creation-manager` followed by your request. In Codex, select the skill with `/skills` or a `$` mention, then send the request. Downstream skills that the registry marks "Codex: $ only" are invoked as `$skill-name`.

```text
/video-creation-manager Plan a 45-second product launch film for our analytics app.
Attached: logo.svg, brand-guide.pdf, and script.docx.
Targets: YouTube 16:9 and a 9:16 reel.
```

**Automatically:** describe a video task, paste a script, or attach assets. A compatible host can load the manager from its description. Example:

```text
Animate this conference flyer into a 15-second vertical event promo. Here is the flyer and our logo.
```

## Inputs

- **Brief (required):** video type, objective, duration, formats, platform, audience, tone, language, deadline, and budget constraints.
- **Script (optional):** voice-over or on-screen copy. A brief-writing skill can draft one if absent.
- **Attachments (optional):** logos, brand guides, flyers, images, Figma links, decks, CSV/XLSX data, reference videos, caption files, URLs.
- **Constraints (optional):** aspect ratios, voice policy, music, paid-service budget.

The manager asks at most three questions in one message and only where answers change the skill chain or cost. Other gaps become documented assumptions in the production plan.

## What you receive

1. An approved production plan based on the skill's nine-section template.
2. Progress notes only at approval points, failures, and gap installs.
3. Final master render plus requested formats (for example 16:9, 9:16, 1:1, 4:5) and caption files.
4. A quality report with Pass/Fail/N/A results and measured values.
5. A changelog of installed skills or registry changes.

Actual rendering requires installed downstream skills and tools; this repository supplies orchestration only.

## Selector commands

The selector is optional help for Phase 3 and requires Python 3 (standard library only).

```bash
# Consistency check
python3 skills/video-creation-manager/scripts/select_skills.py --validate
# Expected: PASS: 62 skills, 14 routes, 10 special cases.

# Rank a brief and build a candidate chain
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png

# Read a brief from a file and report missing local skills
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief-file brief.txt \
  --check-installed \
  --skills-dir "$HOME/.claude/skills"

# JSON output
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a Vox-style explainer about climate change" \
  --json

# Help
python3 skills/video-creation-manager/scripts/select_skills.py --help
```

Use `python` on Windows where `python3` is unavailable.

### Captured sample result

For the product-launch example, the selector produces:

- **Video type candidate:** Product launch, score 6.
- **Engine field:** "Engine used by launch-video (confirm in its SKILL.md)".
- **Candidate chain:** `/brand-intake`, `/media-use`, `/launch-video`, `/remotion-render`, `/reel-export`, `/ffmpeg-skill`.
- **Warnings:** check Node.js + Remotion and Remotion licence for `remotion-render`; check ffmpeg binary and in-place editing for `ffmpeg-skill`.

The manager must confirm the engine and final chain against the chosen skill's `SKILL.md` before production.

### Scanned folders for `--check-installed`

`~/.claude/skills`, `./.claude/skills`, `~/.agents/skills`, `./.agents/skills`, `~/.codex/skills`, plus any `--skills-dir` paths.

## Routing examples

| Brief | Typical routing emphasis |
|---|---|
| 45-second product launch film with brand guide and script | Launch route (`launch-video`; tie-breaks may choose `apple-launch-film`, `saas-animation`, or `video-shotcraft`), brand intake, media support, delivery. |
| Event flyer turned into vertical promo | Flyer animation with `flyer-animator` (V2); avoid `flyer-animator-v1` unless requested or V2 fails. |
| Slide deck for a webinar | Presentation slides via `slideshow` and HyperFrames engine/delivery. |
| Deck for investors | Pitch-deck route with `slideshow`, HyperFrames, brand intake, and media support. |
| Chart from a CSV | Animated infographic/data-chart route with `animated-chart` and attachment signal. |
| Parallax motion poster | Known gap; `loop-cover` is partial. Use `find-skills` to search, vet, propose, and install with approval. |

## Rules the manager follows

- Explicit user-named skills take precedence over automatic routing; note conflicts in the plan.
- Prefer installed skills; install only after stating source and getting approval.
- Keep one rendering engine per composition; never mix Remotion and HyperFrames.
- Do not label a quality check as passed without measuring it.
- Warn and offer a fallback when a dependency is missing.
- Do not use copyrighted music, fonts, footage, or characters without confirmed licence; do not generate a real person's likeness or voice without documented consent.

## Limitations

- Selector ranking is heuristic: keyword scoring and trigger overlap are starting points. "Cinematic documentary" can tie between Cinematic film and Documentary.
- Some engines are not resolved in the routing data and say "confirm in its SKILL.md".
- Only the manager is bundled; 61 other registered skills are external.
- Python 3 is missing from the bundle's environment-check table; treat it as a selector prerequisite.
- The skill declares no semantic version.

## Next steps

- [Architecture](Architecture)
- [Troubleshooting](Troubleshooting)
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites)
- [Home](Home)
