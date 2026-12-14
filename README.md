# Video Creation Manager

**An Agent Skill that chooses, orders, and invokes the right installed video-creation skills for a brief, script, and attachments — and checks the result before delivery.**

## GitHub repository description

> Agent skill that orchestrates enterprise-grade video production from a brief, script and attachments. It selects, orders and invokes installed video-creation skills for films, documentaries, ads, explainers, motion graphics, flyers, reels, slides and pitch decks; runs planning, gap checks and quality gates; and fills gaps via find-skills.

This description is 340 characters, within GitHub's 350-character repository description limit.

## Overview and problem solved

Video creators accumulate many specialised skills: cinematic film, documentary, flyer animation, motion graphics, animated charts, ads, product launches, explainers, motion posters, title sequences, social reels, presentation slides, pitch-deck videos, and more. Knowing which skills to combine, in what order, and which dependencies they need is difficult.

**Video Creation Manager** acts as the production lead. It:

- Reads the brief, script, and attachments before choosing anything.
- Selects the smallest suitable chain of installed skills and explains why each one is included.
- Fills capability gaps through `find-skills`, with user approval before any installation.
- Enforces approvals, dependency checks, and a measured quality gate.
- Hands off outputs between skills explicitly and delivers the master render, requested formats, a quality report, and a changelog.

The manager orchestrates; it does not reimplement work that an installed production skill already performs.

## Key features

- **Seven-phase workflow:** intake, brand and brief, skill selection, gap check, production, post-production, and quality gate.
- **62-skill registry:** intake, producer, engine, effects, media, delivery, and utility skills with slash commands, trigger phrases, sources, and caveats.
- **14 routing categories:** from cinematic film, documentary, flyer animation, and explainers to presentation slides and pitch-deck videos.
- **Explicit and automatic invocation:** respects a user-named skill, or selects skills from the brief and trigger phrases when none is named.
- **Gap discovery:** uses `find-skills` and the Skills CLI to search, vet, propose, install, configure, and register missing capabilities only after approval.
- **Dependency checks and fallbacks:** flags ElevenLabs, npm packages, Remotion licensing, the agent-video-toolkit server, ffmpeg, network access, and other caveats before production.
- **Release gate:** checks story, accessibility, brand, motion safety, captions, audio loudness, technical delivery, licensing, and handover against cited standards.
- **Local selector script:** a Python 3 standard-library helper that ranks routes, suggests a candidate chain, matches trigger phrases, flags known gaps, warns about dependencies, and optionally checks installed skill folders.
- **Portable package:** follows the open Agent Skills folder format (`SKILL.md` plus `references/`, `assets/`, and `scripts/`) and ships with an unchanged `.skill` archive.

## How it works across its phases

| Phase | What the manager does |
|---|---|
| 1. Intake | Reads the brief, script, and attachments; extracts production constraints; asks at most three clarifying questions when an answer would change the skill chain or cost; records defaults as assumptions. |
| 2. Brand and brief | Runs brand intake when needed, sharpens rough briefs, analyses reference videos, and offers stress-testing for vague or high-stakes briefs. |
| 3. Skill selection | Uses the selector for a first ranking, classifies the video type with the routing matrix, builds the chain, confirms third-party skills against their own `SKILL.md`, and fills the production-plan template. |
| 4. Gap check | Verifies installed skills and dependencies; searches for missing capabilities with `find-skills`; presents options; installs only after approval; updates the registry and validation. |
| 5. Production | Gets approval for the plan (and storyboard or animatic where required), invokes the chain in order, passes outputs forward, and applies documented fallbacks on failure. |
| 6. Post-production | Adds voice-over, music, and captions; renders with the chosen engine; produces requested formats such as 9:16 reels or 1:1 and 4:5 crops. |
| 7. Quality gate | Checks every deliverable against the bundled release checklist, measures what can be measured with ffmpeg/ffprobe, fixes failures, and delivers only when applicable checks pass or open items are explained. |

## Repository structure

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
├── .gitignore
├── docs/                              # Detailed documentation and link-verification report
├── wiki/                              # Wiki-ready Markdown pages
├── skills/
│   └── video-creation-manager/        # Browsable, byte-identical skill folder
│       ├── SKILL.md
│       ├── references/
│       ├── assets/
│       └── scripts/select_skills.py
└── dist/
    └── video-creation-manager.skill  # Original distributable archive, unchanged
```

See [`skills/video-creation-manager/SKILL.md`](skills/video-creation-manager/SKILL.md) for the operational instructions and [`docs/architecture.md`](docs/architecture.md) for a guided explanation.

## Quick start and installation

### 1. Get the files

Clone or download this repository, then work from the repository root. The installed skill is the folder `skills/video-creation-manager/`; `dist/video-creation-manager.skill` is the packaged archive.

### 2. Install the skill folder

**Claude Code** loads personal skills from `~/.claude/skills/<skill-name>/` and project skills from `.claude/skills/<skill-name>/` (verified against the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) on 2026-12-14).

```bash
# Personal install (macOS, Linux, or Git Bash)
mkdir -p ~/.claude/skills
cp -R skills/video-creation-manager ~/.claude/skills/video-creation-manager
```

```powershell
# Personal install (Windows PowerShell)
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force "skills\video-creation-manager" "$HOME\.claude\skills\video-creation-manager"
```

For a project-scoped install, copy the same folder to `.claude/skills/video-creation-manager/` inside your project.

**Codex** discovers repository skills under `.agents/skills/` and user skills under `$HOME/.agents/skills/` (verified against the [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) on 2026-12-14). Copy `skills/video-creation-manager` to one of those locations, for example `~/.agents/skills/video-creation-manager` on macOS or Linux.

**Other Agent Skills clients:** follow your client's instructions for installing a skill folder that contains `SKILL.md` (see the [Agent Skills overview](https://agentskills.io) and [`docs/installation.md`](docs/installation.md)). Importing the `.skill` archive directly is client-dependent and is not claimed here as a universal install method; if your client does not import it, install the extracted folder.

### 3. Validate the installation

Run the selector validator (use `python3` or `python` as available):

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --validate
```

Expected result:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

### 4. Invoke it

- **Explicitly:** type `/video-creation-manager` followed by your request in a host that supports slash-command skill invocation.
- **In Codex:** select the skill with `/skills` or a `$` mention, as described in the Codex documentation, then describe the video task.
- **Automatically:** describe a video task, paste a script, or attach assets such as a flyer, deck, logo, or data file. The manager's description and trigger phrases allow compatible hosts to load it without naming it.

Full platform notes, verification status, and untested paths are in [`docs/installation.md`](docs/installation.md).

## Prerequisites and dependencies summary

| Category | Requirement |
|---|---|
| Agent runtime | An Agent Skills-compatible host that can load `SKILL.md`; verified documentation paths are documented for Claude Code and Codex. |
| Python 3 (selector only) | Standard library only; no `pip install` is needed. Validated in this repository's verification environment with Python 3.12.10. Use `python3` on Unix-like systems or `python` on Windows if `python3` is unavailable. |
| Node.js and npm | Needed for the Skills CLI (`npx skills`) and for downstream Remotion, HyperFrames, and GSAP production skills. The bundle recommends Node.js LTS without pinning a version. |
| ffmpeg and ffprobe | Needed for media trimming, transcoding, crops, loudness measurement, and technical verification in supported production chains. |
| Network access | Needed for `find-skills`, npm/GitHub access, and API-based downstream skills. Offline fallbacks are documented in the bundled dependency table. |
| External video skills | Only the manager is bundled. The other 61 registered skills must be installed separately or proposed through `find-skills` and installed with user approval. |
| Optional services and credentials | Some routes use ElevenLabs, the agent-video-toolkit server, Figma access, the agent-browser CLI, or per-project npm installs. Never commit credentials. |

**Important:** Python 3 is required for the bundled selector script even though the bundle's own environment-check table does not list it. This repository records that gap in [`docs/dependencies.md`](docs/dependencies.md) without modifying the skill files.

The full prerequisite matrix, optional-service caveats, Remotion licensing note, and standards references are in [`docs/dependencies.md`](docs/dependencies.md).

## Usage examples

### Explicit invocation

```text
/video-creation-manager Plan a 45-second product launch film for our analytics app. Attached: logo.svg, brand-guide.pdf, and script.docx. Target: YouTube 16:9 and a 9:16 reel.
```

The manager reads the inputs, runs the production workflow, presents a skill chain and production plan for approval, then coordinates the installed skills. In Codex, select the skill through `/skills` or `$` mention and send the same request.

### Automatic invocation

```text
Animate this conference flyer into a 15-second vertical event promo. Here is the flyer and our logo.
```

A compatible host can load the manager automatically because the request matches its description and trigger phrases. The manager should route it through flyer animation, brand intake if needed, delivery, and quality checks.

### Using the selector directly

```bash
# Rank routes and build a candidate chain
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png

# Read a brief from a file and check installed skill folders
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief-file brief.txt \
  --check-installed \
  --skills-dir "$HOME/.claude/skills"

# Machine-readable output
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a Vox-style explainer about climate change" \
  --json

# Registry and routing consistency check
python3 skills/video-creation-manager/scripts/select_skills.py --validate
```

The selector is a starting point, not an autonomous decision-maker. Its docstring, the routing matrix, and [`docs/usage.md`](docs/usage.md) explain how the manager confirms candidates against the brief.

### Example requests to try

| Request | Expected routing emphasis |
|---|---|
| "Create a cinematic documentary about our company's history." | Documentary or cinematic-film route; confirm the tie against the brief and check the producer's engine. |
| "Build a 6-slide presentation video from this deck for our webinar." | Presentation slides via `slideshow`, HyperFrames, and delivery skills. |
| "Make a 3D title sequence and a 9:16 teaser." | Title sequence plus social-reel delivery skills. |
| "Animate this chart for LinkedIn from sales.csv." | Animated infographic/data-chart route with chart and capture skills. |
| "Make a parallax motion poster from this image." | Known gap: `loop-cover` covers looping covers; the manager should run the gap check through `find-skills`. |

More worked examples and output descriptions are in [`docs/usage.md`](docs/usage.md) and the [Usage wiki page](wiki/Usage.md).

## Development year

**Development year: 2026.**

The determination is based on the creation and modification dates of the key files in the source directory:

- `Prompt.txt` was created on 2026-12-14 and last modified on 2026-12-14 (local time, UTC+01:00).
- `video-creation-manager.skill` was created on 2026-12-14 at 15:51:37 and modified at 15:51:38 (UTC+01:00).
- Every file inside the archive (`SKILL.md`, registry, routing, checklist, dependencies, template, and selector script) carries a ZIP timestamp on 2026-12-14 between 15:41 and 15:43. ZIP timestamps are timezone-naive and have two-second resolution; they fall within the same local creation window as the archive.

The MIT copyright year is 2026. See [`CHANGELOG.md`](CHANGELOG.md) for the initial release record.

## Compatibility and limitations

- **Skill format:** a `SKILL.md` folder with YAML frontmatter (`name` and `description`), plus `references/`, `assets/`, and `scripts/`; this matches the open Agent Skills layout.
- **Verified client documentation:** installation paths in this repository were checked against current Claude Code and Codex documentation on 2026-12-14. Other clients are supported in principle if they implement Agent Skills, but they were not individually tested here.
- **`.skill` archive import:** `dist/video-creation-manager.skill` is a valid ZIP archive with a top-level `video-creation-manager/` folder. Direct import of `.skill` files is client-dependent and is not asserted as universal.
- **External skills are not bundled:** availability, triggers, and caveats for the other 61 registered skills come from the bundled registry, which was assembled from the user's installed-skills table. The repository does not install or audit those skills.
- **Selector is heuristic:** keyword scoring and trigger overlap produce candidate rankings. Ties are resolved by route order; for example, a brief containing both "cinematic" and "documentary" can tie between those two routes. Some engines are recorded as "confirm in its SKILL.md". The manager must confirm the type and engine before production.
- **Unlisted Python dependency:** the bundled `references/dependencies.md` does not mention Python 3, although the selector requires it. This repository documents Python 3 as a selector prerequisite.
- **No skill semantic version:** the source `SKILL.md` declares no version, so none is invented here.
- **No guarantee of production output:** video rendering requires external skills, models, media, and tools whose outputs and licences are outside this repository's control.

## Documentation and wiki

- **Documentation:**
  - [Architecture and workflow](docs/architecture.md)
  - [Installation](docs/installation.md)
  - [Usage](docs/usage.md)
  - [Dependencies and prerequisites](docs/dependencies.md)
  - [Troubleshooting](docs/troubleshooting.md)
  - [Maintenance](docs/maintenance.md)
  - [Link verification report](docs/link-verification.md)
- **Wiki:** start at [`wiki/Home.md`](wiki/Home.md)
  - [Installation](wiki/Installation.md)
  - [Dependencies and Prerequisites](wiki/Dependencies-and-Prerequisites.md)
  - [Usage](wiki/Usage.md)
  - [Architecture](wiki/Architecture.md)
  - [Troubleshooting](wiki/Troubleshooting.md)
  - [Maintenance](wiki/Maintenance.md)

The `wiki/` files are ready to copy into the repository's GitHub wiki. See [`docs/maintenance.md`](docs/maintenance.md) for publication steps.

## Related repositories

Other verified public repositories by the author, [Prof. Etemi Joshua Garba](https://github.com/etemigarba):

- [Agentic-Engineering-Skills](https://github.com/etemigarba/Agentic-Engineering-Skills) — technology-agnostic engineering skills across the software lifecycle.
- [Loop-Engineer-Skill](https://github.com/etemigarba/Loop-Engineer-Skill) — bounded, self-correcting agent task loops with verification and retry budgets.
- [etemi-create-skill-skill](https://github.com/etemigarba/etemi-create-skill-skill) — converts prompts and workflows into installable skills.

Every URL in this README is listed and verified in [`docs/link-verification.md`](docs/link-verification.md). No link points to an unpublished repository, wiki, or issue tracker.

## Contributing

Contributions are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the validation checklist, registry-update rules, and link-verification expectations. In short:

1. Keep registry Markdown and JSON, and routing Markdown and JSON, in sync.
2. Preserve byte identity between `skills/video-creation-manager/` and `dist/video-creation-manager.skill` unless you are intentionally repackaging the skill.
3. Run `select_skills.py --validate` and link checks before opening a pull request.

## License

Released under the [MIT License](LICENSE).

```text
Copyright (c) 2026 Prof. Etemi Joshua Garba
```

The repository is free and open source. Adoption, editing, and refactoring require no explicit permission beyond the MIT License. You may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of the work, provided the copyright and permission notice are included in all copies or substantial portions of the software.

## Verification status

Verified on **2026-12-14**:

- `dist/video-creation-manager.skill` SHA-256: `c0bc1377ee2a5e991d7c70ecd986b2835c28a703a477a3dbd4cad676bdf231a2`; archive integrity passes.
- All nine extracted skill files match their archive entries byte for byte.
- `select_skills.py --validate` reports `PASS: 62 skills, 14 routes, 10 special cases.`
- License, description length, development year, relative links, wiki links, anchors, and live external URLs are checked in [`docs/link-verification.md`](docs/link-verification.md).
- No files under `skills/video-creation-manager/` or `dist/` were modified during repository packaging.
