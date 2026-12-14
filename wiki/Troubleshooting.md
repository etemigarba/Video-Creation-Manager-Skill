# Troubleshooting

## The skill does not load

1. Check the folder path ends in `video-creation-manager/SKILL.md`.
2. Confirm `SKILL.md` starts with `---` and has `name: video-creation-manager` and a `description`.
3. Verify the skills directory:
   - Claude Code: `~/.claude/skills/video-creation-manager/` or `.claude/skills/video-creation-manager/`.
   - Codex: `$HOME/.agents/skills/video-creation-manager/` or `.agents/skills/video-creation-manager/`.
   - Other clients: see [Installation](Installation).
4. Reload skills or restart the client.

## Direct `.skill` import fails

The `.skill` file is a ZIP archive, not an installer. Use it only with clients that explicitly import `.skill` bundles; otherwise extract it and install the folder.

```bash
python3 -m zipfile -t dist/video-creation-manager.skill
```

A non-zero exit code means the archive is corrupt or incomplete.

## Python selector problems

### `python3` not found

On Windows, try `python --version` and use `python` instead of `python3`. Python 3 is required.

### `No skill folders found to scan; pass --skills-dir.`

None of the default folders contained `SKILL.md` files. Pass your skill folder explicitly:

```bash
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Animate this flyer" \
  --check-installed \
  --skills-dir "$HOME/.claude/skills"
```

Default scanned folders: `~/.claude/skills`, `./.claude/skills`, `~/.agents/skills`, `./.agents/skills`, `~/.codex/skills`, plus `--skills-dir` paths.

### `Not found locally: ...`

A candidate skill was not found in the scanned folders. It may be absent or installed elsewhere. If it is genuinely missing, search with `find-skills`, vet candidates, present one or two options, and install only after approval. Then update the registry and routing files and re-run `--validate`.

### Validation fails

Check the error:

| Error theme | Fix |
|---|---|
| Duplicate skill names | Remove the duplicate in `skill-registry.json`. |
| `unique_skills` mismatch | Update `unique_skills` to match the list length. |
| Unknown role | Use `intake`, `producer`, `engine`, `effects`, `media`, `delivery`, or `utility`. |
| Missing slash prefix | Every `slash` value must start with `/`. |
| Route or special case references unregistered skill | Add the skill to the registry or fix the reference. |
| Skill missing from `skill-registry.md` | Add its table row with backticked skill name. |

Validation does not compare every route detail in Markdown and JSON; check both manually after routing edits.

### Unexpected video type

The selector uses keyword weights and filename signals. Mixed briefs can tie; for example "cinematic documentary" scores Cinematic film and Documentary equally and route order decides. Restate the video type explicitly in the brief, attach descriptively named files, and let the manager confirm with the routing matrix. Treat the selector output as a candidate list.

### Engine says "confirm in its SKILL.md"

Read the primary producer's `SKILL.md` before fixing the engine or render step. Default delivery skills in the candidate chain may not match the producer's actual engine.

## Dependency problems

| Missing dependency | What to do |
|---|---|
| ElevenLabs key | Offer user-recorded voice-over via `/media-use` or a captions-only cut. |
| agent-video-toolkit server | Use `vox-explainer` fallback. |
| npm project packages | Run `npm install` with approval or choose fallback. |
| Remotion licence unclear | Ask organisation size once or run `/remotion-license`; verify current terms at [Remotion licence](https://www.remotion.dev/docs/license). |
| ffmpeg or ffprobe | Install with approval or avoid local media processing. |
| Network unavailable | Use local files or user-supplied audio/transcripts. |

If a skill fails, read the error, fix input or environment once, retry, then switch to the documented fallback and tell the user.

## Quality or production problems

- **Mixed engines:** never mix Remotion and HyperFrames in one composition. Use `remotion-render` only for Remotion and `hyperframes-cli` only for HyperFrames.
- **Failed quality check:** measure with ffmpeg/ffprobe, fix, and recheck. Report unresolved items with reasons; never claim an unmeasured pass.
- **Missing capability such as a parallax motion poster:** run the gap check with `find-skills`; present vetted options; install only after approval.

## Link or wiki problems

If a link returns 404, remove or replace it and update the verification report. Author repository URLs under `https://github.com/etemigarba/` must be checked live against both HTTPS and the GitHub API; do not guess repository names. Wiki links such as `[Usage](Usage)` must match a file in the wiki (`Usage.md`).

## Next steps

- [Installation](Installation)
- [Usage](Usage)
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites)
- [Maintenance](Maintenance)
- [Home](Home)
