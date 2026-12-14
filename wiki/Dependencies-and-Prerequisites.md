# Dependencies and Prerequisites

This page distinguishes what the manager needs from what external video-production skills need. For full detail, see `docs/dependencies.md` in the repository.

## Required or commonly needed

| Item | Needed for | Notes |
|---|---|---|
| Agent Skills-compatible runtime | Loading the manager | Client must read `SKILL.md` and support skill invocation. Verified loading docs: [Claude Code](https://code.claude.com/docs/en/skills) and [Codex](https://learn.chatgpt.com/docs/build-skills); format overview: [Agent Skills](https://agentskills.io). |
| Python 3 | Selector script only | Standard library only; no `pip install`. Verified with Python 3.12.10. Use `python3` or `python`. **Missing from the bundle's own environment table**; documented here as a prerequisite for the selector. |
| Node.js and npm | Skills CLI gap workflow and Remotion, HyperFrames, GSAP chains | Bundle recommends Node.js LTS without pinning a version. |
| ffmpeg and ffprobe | Media edits, format conversion, loudness and technical measurement | Install with user approval when missing. No exact version pinned. |
| Network access | `find-skills`, npm/GitHub access, API-based skills | Offer offline alternatives where possible. |
| Skills CLI / `find-skills` | Finding and installing missing capabilities | Check `npx skills --help`; installs require approval. See [Skills CLI docs](https://www.skills.sh/docs). |
| External video skills | Production beyond orchestration | Only the manager is bundled. The other 61 registered skills must exist in the environment or be proposed through `find-skills`. |

**Not required:** no `pip install`, no database or server, no API key for the manager itself.

## Optional service and skill dependencies

| Skill or group | Dependency or caveat | Fallback |
|---|---|---|
| `motion-video-director` | May need ElevenLabs (`ELEVENLABS_API_KEY` or skill config). | User-recorded voice-over via `/media-use`, or captions-only cut. |
| `motionmaxxing` | May need ElevenLabs. | `remotion-motion-designer` without voice. |
| `video_toolkit` | Needs agent-video-toolkit server tools in the session. | `vox-explainer`. |
| `video-shotcraft` | Per-project `npm install`. | Install with approval, or use `launch-video`. |
| `vox-explainer`, `video-keyframes`, `video-notes`, `video-transcribe`, `yt-dlp` | Registry marks these "Codex: $ only"; use `$skill-name` in Codex. | Documented per-skill fallbacks in `references/dependencies.md`. |
| `yt-dlp` | User must confirm rights to downloaded media. | Ask user to supply the file. |
| `motion` | Instructions written in Chinese. | `remotion-motion-designer`. |
| `agent-browser` | Agent-browser CLI required. | Ask for screenshots or a screen recording. |
| `ffmpeg-skill` | Edits files in place; work on copies. | Use `ffmpeg` for command-only help. |
| `remotion-*` | Node.js, Remotion packages, Remotion licence check. | HyperFrames route where the producer allows. |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `remotion-to-hyperframes` | Node.js and HyperFrames setup. | Remotion route via `/remotion-best-practices`. |
| `gsap-core` | GSAP library in project dependencies. | Remotion interpolation helpers. |
| `figma` | Access to the Figma file. | Ask for exported PNG or SVG. |
| `brand-intake` | Must run first for its pack. | Run it before related producer skills when no brand pack exists. |

These caveats come from the bundled dependency table, which cites the user's installed-skills table. Verify external service terms and availability at use time.

## Remotion licence

The bundle states that individuals and organisations of up to three people may use Remotion free, including commercially, while organisations of four or more need a Company Licence; Remotion 5.0 counts contractors and founders toward headcount. When organisation size is unknown and Remotion is in the chain, ask once or run `/remotion-license`. Check the current terms at the [Remotion licence page](https://www.remotion.dev/docs/license).

## Quality standards cited by the bundle

- ITU-R BT.1848-1 (safe areas) — [ITU page](https://www.itu.int/rec/R-REC-BT.1848/en).
- WCAG 2.2 SC 1.2.2, 1.4.3, 2.3.1 — [WCAG 2.2](https://www.w3.org/TR/WCAG22/).
- BBC Subtitle Guidelines — [BBC guidance](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/).
- Netflix Timed Text Style Guide — [Netflix guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements).
- EBU R 128 and Supplement s1, ATSC A/85, AES TD1008 — cited by name without links because candidate URLs were blocked (403) or missing (404) during automated verification.
- YouTube recommended upload encoding settings — [YouTube help](https://support.google.com/youtube/answer/1722171).
- Remotion licence — [Remotion licence page](https://www.remotion.dev/docs/license).

Reopen cited sources before high-stakes delivery; standards and platform limits change.

## Security and secrets

- Never commit API keys, tokens, passwords, `.env` files, or local machine paths.
- The manager's selector script is local and read-only; it makes no network calls.
- Vet external skills before installation and install only with user approval.
- MIT covers this repository only; third-party skills, media, fonts, and services keep their own licences.

## Next steps

- [Installation](Installation)
- [Usage](Usage)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
