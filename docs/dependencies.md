# Dependencies and Prerequisites

This page separates what the manager itself needs from what downstream video-production skills need. The manager bundle's own dependency notes are in [`references/dependencies.md`](../skills/video-creation-manager/references/dependencies.md); many of those notes originate from the user's installed-skills table and are attributed guidance, not independent audits by this repository.

## Prerequisite matrix

| Category | Needed for | Requirement and verification status | Source / note |
|---|---|---|---|
| Agent Skills runtime | Loading and invoking the manager | An Agent Skills-compatible client that reads `SKILL.md` with `name` and `description` and supports explicit and/or automatic invocation. Official loading paths were checked on 2026-12-14 for [Claude Code](https://code.claude.com/docs/en/skills) and [Codex](https://learn.chatgpt.com/docs/build-skills); general format at [Agent Skills](https://agentskills.io). No minimum client version is stated by the bundle. | `SKILL.md` frontmatter and invocation rules; official docs. |
| Python 3 | Selector script only (`scripts/select_skills.py`) | **Required for the selector.** Standard library only; no `pip install` needed. Verified in this repository's environment with Python 3.12.10. On Windows, `python` may be the available command. | `SKILL.md` Phase 3; selector shebang and imports. **Not listed in the bundled environment table**; recorded here as a documentation gap. |
| Node.js and npm | Skills CLI (`find-skills`) and downstream Remotion, HyperFrames, and GSAP chains | Required for the `npx skills` workflow and for most production chains. The bundle recommends Node.js LTS without pinning an exact version. | `references/dependencies.md` environment checks. |
| ffmpeg and ffprobe | Media trimming, transcoding, crops, loudness and true-peak measurement, technical verification | Required when those operations are in the chosen chain or quality gate. No exact version is pinned. The bundle suggests installing with the user's approval (`brew`, `apt-get`, or `winget`). | `references/dependencies.md`; `SKILL.md` Phases 6–7. |
| Network access | `find-skills`, npm and GitHub access, API-based skills | Required for gap discovery, installs, and online services. The bundle advises telling the user which step needs the network and offering offline alternatives where possible. | `references/dependencies.md`. |
| Skills CLI and `find-skills` | Searching, vetting, and installing a missing capability | `npx skills --help` checks availability; `npx` fetches the CLI on first use and needs network access. `find-skills` is registered as a utility skill. Installation requires explicit user approval. | [Skills CLI docs](https://www.skills.sh/docs), [vercel-labs/skills](https://github.com/vercel-labs/skills), `SKILL.md` Phase 4. |
| Other registered video skills | Production beyond orchestration | **Not bundled here.** The registry lists 62 unique skills in total; Video Creation Manager is one of them, so the other 61 are external capabilities. They must be installed in the agent environment or proposed through `find-skills`. | `skills/video-creation-manager/references/skill-registry.md` and `.json`. |

## What is not required

- **No `pip install`:** `select_skills.py` uses only `argparse`, `json`, `os`, `re`, `sys`, and `pathlib`.
- **No database, server, or web service:** the manager is an instruction and reference package with a local CLI helper.
- **No API key for the manager itself:** API keys belong to optional downstream skills and services, never to this repository.

## Routes and registered skills

The registry groups 62 skills across seven roles:

| Role | Count | Examples |
|---|---:|---|
| Intake | 8 | `brand-intake`, `motion-brief-writer`, `reference-to-motion`, `grilling`, `reverse-any-video` |
| Producer | 21 | `cinematic-film`, `animated-chart`, `flyer-animator`, `launch-video`, `vox-explainer`, `slideshow`, `motion-video-director` |
| Engine | 5 | `remotion-best-practices`, `remotion-create`, `hyperframes`, `gsap-core`, `motion` |
| Effects | 7 | `motion-effects`, `remotion-elements`, `remotion-maps`, `remotion-markup`, `figma` |
| Media | 7 | `remotion-captions`, `remotion-multimedia`, `media-use`, `video-keyframes`, `yt-dlp` |
| Delivery | 6 | `reel-export`, `remotion-render`, `remotion-studio`, `hyperframes-cli`, `ffmpeg-skill`, `ffmpeg` |
| Utility | 8 | `remotion-docs`, `remotion-license`, `agent-browser`, `find-skills` |

The routing data maps 14 video types to a primary producer, engine, required and optional support, and delivery skills. All 62 skills and 14 routes are checked by `select_skills.py --validate`.

## Optional and per-skill dependencies

The following caveats are recorded in the bundled dependency table. Treat them as guidance to verify at use time, especially service terms and licences.

| Skill or group | Dependency or caveat | Fallback described in the bundle |
|---|---|---|
| `motion-video-director` | May need ElevenLabs for voice; check `ELEVENLABS_API_KEY` or the skill's own configuration. | User-recorded voice-over through `/media-use`, or a captions-only cut. |
| `motionmaxxing` | May need ElevenLabs. | `remotion-motion-designer` for a sting without voice. |
| `video_toolkit` | Needs the agent-video-toolkit server with its tools visible in the session. | `vox-explainer`. |
| `video-shotcraft` | Each video project needs `npm install`; check `node_modules` in the project. | Run `npm install` with approval; otherwise `launch-video`. |
| `vox-explainer`, `video-keyframes`, `video-notes`, `video-transcribe`, `yt-dlp` | Marked "Codex: $ only" in the registry; in Codex invoke as `$skill-name`. Elsewhere confirm the skill is installed. | Explainer: `video_toolkit`. Frames: `ffmpeg-skill`. Transcripts: ask for a transcript/caption file. Downloads: ask for the file. |
| `yt-dlp` | Downloading third-party media requires the user to confirm rights to the source. | Ask the user to supply the file. |
| `motion` | Instructions are written in Chinese; confirm the user can work with them or says output notes may need translation. | `remotion-motion-designer`. |
| `agent-browser` | Agent-browser CLI must be present; check `agent-browser --help`. | Ask the user for screenshots or a screen recording. |
| `ffmpeg-skill` | Edits files in place. Work on copies, never on the user's only original. | `ffmpeg` to write a command for the user to run. |
| `remotion-*` skills | Node.js, Remotion packages, and Remotion licence check. | HyperFrames route via `/hyperframes`, if the producer allows. |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `remotion-to-hyperframes` | Node.js and HyperFrames setup. | Remotion route via `/remotion-best-practices`. |
| `gsap-core` | GSAP library in project dependencies. | Remotion interpolation helpers. |
| `figma` | Access to the Figma file via the user's link. | Ask for exported PNG or SVG frames. |
| `brand-intake` | Must run first for its pack (charlie947 skills). | Run before the related producer skill when no brand pack exists. |

## Remotion licence note

The bundled dependency table states: individuals and organisations of up to three people may use Remotion free, including commercially; organisations of four or more need a Company Licence, and Remotion 5.0 counts contractors and founders toward headcount. When organisation size is unknown and Remotion is in the chain, the manager asks once or runs `/remotion-license`.

These terms can change. Verify the current terms at the [Remotion licence page](https://www.remotion.dev/docs/license) before paid or organisational production. This repository does not provide legal advice.

## Gap-install workflow (`find-skills`)

When no installed skill covers a capability, or the routing matrix marks a known gap (for example, a dedicated parallax motion poster):

1. Search with two or three phrasings: `npx skills find <keywords>`.
2. Vet each candidate: owner and repository, install count, last update, and `SKILL.md` contents (scripts, network calls, licenses).
3. Present the best one or two options with source and what they add.
4. Install only after user approval: `npx skills add <owner/repo@skill>` (optionally `-g` for a global install if the user wants it everywhere).
5. Read the new `SKILL.md`, install its dependencies, and run a minimal test.
6. Register it in both registry files and, if routing changes, both routing files; then run `python3 skills/video-creation-manager/scripts/select_skills.py --validate`.

Source attribution in the bundle: `vercel-labs/skills` `find-skills`, documented at [Skills CLI documentation](https://www.skills.sh/docs).

## Quality and compliance references

The bundled quality checklist cites these standards and guides. Names and links were checked where possible on 2026-12-14; some standards bodies block automated checks or use different pages, so those are cited by name without a hyperlink here.

| Topic | Reference | Link status in verification |
|---|---|---|
| Safe areas, 16:9 | ITU-R BT.1848-1 (2015) | [ITU recommendation page](https://www.itu.int/rec/R-REC-BT.1848/en) reachable (HTTP 200). |
| Contrast, captions, flashing | W3C WCAG 2.2, SC 1.2.2, 1.4.3, 2.3.1 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) reachable (HTTP 200). |
| Subtitle guidance | BBC Subtitle Guidelines | [BBC subtitle guidance](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/) reachable (HTTP 200). |
| Timed-text style | Netflix Timed Text Style Guide | [Netflix Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) reachable (HTTP 200). |
| Broadcast loudness, Europe | EBU R 128 (2023) and Supplement s1 (2020) | Cited by name; automated check of a candidate URL returned HTTP 403, so no link is provided. |
| Broadcast loudness, North America | ATSC A/85 | Cited by name; a candidate URL returned HTTP 404, so no link is provided. |
| Streaming loudness | AES TD1008 (2021) | Cited by name; a candidate URL returned HTTP 403, so no link is provided. |
| Upload encoding | YouTube recommended upload encoding settings | [YouTube encoding settings](https://support.google.com/youtube/answer/1722171) reachable (HTTP 200). |
| Remotion licence | Remotion licence FAQ and pricing | [Remotion licence](https://www.remotion.dev/docs/license) reachable (HTTP 200). |

The checklist advises reopening cited sources before high-stakes delivery because standards and platform limits change.

## Secrets and licence hygiene

- Do not place API keys, tokens, Figma credentials, or `.env` files in the repository or in skill folders. Configure optional credentials in the environment or the external skill's own configuration.
- The repository's [MIT License](../LICENSE) covers this repository's contents. Third-party skills, models, fonts, footage, music, and services keep their own licences and terms.
- Confirm rights for downloaded media and consent for real people's likenesses or voices before production.

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Troubleshooting](troubleshooting.md)
- [Wiki: Dependencies and Prerequisites](../wiki/Dependencies-and-Prerequisites.md)
