# Dependencies and Fallbacks

Check these at Phase 4, before invoking any skill. A failed check means you warn the user, offer the fallback, and wait for their choice when the fallback changes the result or the cost.

## Environment checks
| Need | Check | If missing |
|---|---|---|
| Node.js and npm | `node -v && npm -v` | Ask the user to install Node.js LTS; Remotion, HyperFrames, GSAP and the skills CLI all need it. |
| ffmpeg / ffprobe | `ffmpeg -version` | Install it (`brew install ffmpeg`, `apt-get install ffmpeg`, or `winget install ffmpeg`) with the user's approval. |
| Skills CLI (for `find-skills`) | `npx skills --help` | `npx` fetches it on first use; needs network access to npm and GitHub. |
| Network access | Any skill that downloads, transcribes or calls an API | Tell the user which step needs the network and offer an offline route (local files, user-supplied audio). |

## Skill-specific dependencies
| Skill | Dependency or caveat (from the user's table) | Check | Fallback |
|---|---|---|---|
| `motion-video-director` | May need ElevenLabs for voice | `ELEVENLABS_API_KEY` set, or the skill's own config | User-recorded voice-over through `/media-use`, or a captions-only cut |
| `motionmaxxing` | May need ElevenLabs | As above | `remotion-motion-designer` for the sting, without voice |
| `video_toolkit` | Needs the agent-video-toolkit server | The server's tools are visible in the session | `vox-explainer` |
| `video-shotcraft` | Each video project needs `npm install` | `node_modules` exists in the project | Run `npm install` with approval; otherwise `launch-video` |
| `vox-explainer`, `video-keyframes`, `video-notes`, `video-transcribe`, `yt-dlp` | Marked "Codex: $ only" | In Codex, invoke as `$skill-name`; elsewhere confirm the skill is installed | Explainer: `video_toolkit`. Frames: `ffmpeg-skill`. Transcripts: ask the user for a transcript or caption file. Downloads: ask the user for the file. |
| `yt-dlp` | Downloading third-party media | User confirms they hold the rights to the source | Ask the user to supply the file |
| `motion` | Instructions written in Chinese | You can follow them; tell the user output notes may need translating | `remotion-motion-designer` |
| `agent-browser` | Its CLI must be present (the table says it is) | `agent-browser --help` | Ask the user for screenshots or a screen recording |
| `ffmpeg-skill` | Edits files in place | Work on copies; never on the user's only original | `ffmpeg` to write the command for the user to run |
| `remotion-*` family | Node.js, Remotion packages, Remotion licence | `npx remotion --version` in the project; licence check below | HyperFrames route via `/hyperframes`, if the producer allows |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `remotion-to-hyperframes` | Node.js and HyperFrames | Follow `/hyperframes` setup | Remotion route via `/remotion-best-practices` |
| `gsap-core` | GSAP library (the table notes 8 official GSAP skills) | `gsap` in the project's dependencies | Remotion's own interpolation helpers |
| `figma` | Access to the Figma file | The user's link opens with their access | Ask for exported PNG or SVG frames |
| `brand-intake` | Must run first for its pack (`charlie947` skills) | A brand pack exists for this brand | Run it before any `charlie947` producer skill |

## Remotion licence
Individuals and organisations of up to three people may use Remotion free, including commercially. Organisations of four or more people need a Company Licence (Remotion 5.0 counts contractors and founders toward headcount). When the user's organisation size is unknown and Remotion is in the chain, ask once, or run `/remotion-license`. Source: remotion.dev/docs/license.

## Installing a missing capability with find-skills
1. Search: `npx skills find <keywords>`. Try two or three phrasings (for example "motion poster", "cinemagraph", "parallax poster").
2. Vet: owner and repository, install count, last update, and the SKILL.md contents (scripts, network calls, licences). Prefer established owners.
3. Ask: present the best one or two options with their source and what they add. Do not install without approval.
4. Install: `npx skills add <owner/repo@skill>` (add `-g` for a global install if the user wants it available in every project).
5. Configure: read the new SKILL.md, install its dependencies, and run a minimal test.
6. Register: add it to `skill-registry.md`, `skill-registry.json` and, if routing changes, `routing.json` and `routing-matrix.md`. Run `python3 scripts/select_skills.py --validate`.

Source: vercel-labs/skills `find-skills` (skills.sh).
