# Troubleshooting

## Installation and discovery

### The skill does not appear or cannot be invoked

1. Confirm the folder layout: the installed path must end in `video-creation-manager/SKILL.md`, not a nested copy such as `video-creation-manager/video-creation-manager/SKILL.md`.
2. Confirm the frontmatter exists at the very top of `SKILL.md`, starting with `---`, and contains `name: video-creation-manager` and a `description`.
3. Confirm the client is looking in the right location:
   - Claude Code: `~/.claude/skills/video-creation-manager/` (personal) or `.claude/skills/video-creation-manager/` (project).
   - Codex: `~/.agents/skills/video-creation-manager/` (user) or `.agents/skills/video-creation-manager/` (repository).
   - Other clients: consult [`installation.md`](installation.md) and the client's documentation.
4. Reload or restart the client if it does not detect new skill folders automatically.

### Direct `.skill` archive import fails

`dist/video-creation-manager.skill` is a ZIP archive, not an installer. Use it only in a client that explicitly supports `.skill` archive import. Otherwise extract the archive and install the extracted `video-creation-manager/` folder.

Test the archive from the repository root:

```bash
python3 -m zipfile -t dist/video-creation-manager.skill
```

A non-zero exit code indicates a corrupt download. Re-download the repository.

## Selector script issues

### `python3` is not recognised

On many Windows systems the interpreter is invoked as `python` rather than `python3`. Check:

```powershell
python --version
```

Then rerun commands with `python` in place of `python3`. Python 3 is required for the selector; Python 2 is not supported.

### `No module named ...`

`select_skills.py` uses only the Python standard library. If an import fails, the wrong interpreter or a broken Python installation is likely. Verify with `python3 --version` or `python --version` and use a standard Python 3 installation.

### `No skill folders found to scan; pass --skills-dir.`

The selector's default directories did not exist or contained no `SKILL.md` files. Pass one or more folders explicitly:

```bash
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Animate this flyer" \
  --check-installed \
  --skills-dir "$HOME/.claude/skills"
```

Remember that the selector scans `~/.claude/skills`, `./.claude/skills`, `~/.agents/skills`, `./.agents/skills`, `~/.codex/skills`, plus any `--skills-dir` paths. Other custom client directories are not scanned unless passed.

### `Not found locally: ...`

At least one skill in the candidate chain was not found in the scanned folders. This is a warning, not proof that the skill is absent everywhere. If it is genuinely missing:

1. Identify the capability gap in the production plan.
2. Use `find-skills` to search with two or three phrasings.
3. Vet candidates and present options; install only after approval.
4. Register the installed skill in both registry files and both routing files if routing changes.
5. Re-run `select_skills.py --validate`.

See [`dependencies.md`](dependencies.md) for the gap-install workflow.

### `--validate` fails

Typical causes from the validation checks:

| Message theme | Fix |
|---|---|
| Duplicate skill names in `skill-registry.json` | Remove the duplicate entry. |
| `unique_skills` mismatch | Set `unique_skills` to the actual number of entries. |
| Unknown role | Use one of `intake`, `producer`, `engine`, `effects`, `media`, `delivery`, `utility`. |
| Slash command missing | Ensure every `slash` value starts with `/`. |
| Route references an unregistered skill | Add the skill to the registry or correct the route. |
| Special case references an unregistered skill | Add the skill or correct the special case. |
| Skill missing from `skill-registry.md` | Add the skill row to the Markdown registry, with backticks around the name. |

Validation does not compare every routing Markdown cell with JSON. If validation passes but the docs disagree, compare `routing-matrix.md` and `routing.json` manually.

### The selector picked an unexpected video type

The selector is a keyword and attachment heuristic. Common causes:

- **Mixed brief signals:** a brief about a "cinematic documentary" scores both Cinematic film and Documentary and the route declared first wins the tie. The manager must confirm the type with the brief and routing matrix.
- **Generic words:** words such as "promo", "story", or "launch" can match multiple routes; explicit type words in the brief improve accuracy.
- **Attachment names:** attachment signals are based on filename fragments such as `flyer`, `poster`, `logo`, `pitch`, or extensions such as `.pptx`, `.csv`, `.mp4`. Rename attachments descriptively if needed.
- **Unknown engine:** some routes state "Engine used by ... (confirm in its SKILL.md)". The candidate chain still lists default delivery skills; confirm the engine in the chosen skill before rendering.

Read the candidate ranking as a starting point and record the manager's final decision in the production plan.

## Dependency and production issues

### A dependency is missing

Warn the user, offer the fallback from [`dependencies.md`](dependencies.md), and wait when the fallback changes the result or cost. Do not invoke a skill whose dependency is missing without warning.

| Missing item | Immediate action |
|---|---|
| ElevenLabs key | Offer user-recorded voice-over via `/media-use` or a captions-only cut. |
| agent-video-toolkit server | Use the `vox-explainer` fallback. |
| npm project packages | Run `npm install` with approval or use the documented fallback. |
| Remotion licence uncertainty | Ask once about organisation size or run `/remotion-license`; verify current terms. |
| ffmpeg / ffprobe | Install with approval or use a skill that does not need local media processing. |
| Network access | Offer offline routes using local files or user-supplied audio/transcripts. |

### A chosen skill fails during production

Read the error, fix the input or environment once, and retry. If it fails again, switch to the fallback documented in the routing matrix or dependency table and tell the user. Do not silently substitute a different engine inside the same composition.

### The manager keeps mixing Remotion and HyperFrames

The rule is one rendering engine per composition. Follow the producer's engine or choose by the routing tie-breaks. Convert only on request using `remotion-to-hyperframes`. Use `remotion-render` only for Remotion compositions and `hyperframes-cli` only for HyperFrames projects.

### A quality check fails

Do not report a check as passed without measuring it. Fix failures and recheck. Use ffmpeg/ffprobe for measurable properties such as loudness, true peak, resolution, frame rate, duration, and codec. If an item remains open, list it with the reason instead of claiming a pass.

## Documentation and link issues

### A link returns 404 or a page is missing

1. Remove or replace the link immediately; do not leave a known-broken link in any repository file or wiki page.
2. For author repositories, verify both the web URL and the GitHub API repository record. Never guess a repository name.
3. Re-run the link verification described in [`maintenance.md`](maintenance.md) and update [`link-verification.md`](link-verification.md).

### Wiki links do not work after copying pages

Wiki pages use GitHub wiki page-name links such as `[Usage](Usage)` and `[Dependencies and Prerequisites](Dependencies-and-Prerequisites)`. Keep the page filenames in `wiki/` aligned with those targets. In the repository view, use the relative links from the README to `wiki/*.md`; after publishing to the GitHub wiki, the page-name links resolve inside the wiki.

### A page is blocked by a standards body

Some standards bodies block automated requests (HTTP 403) or have moved pages. Cite those standards by name without a hyperlink unless you can verify an official public URL in a browser and with the link check. The current report is in [`link-verification.md`](link-verification.md).

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Dependencies and prerequisites](dependencies.md)
- [Maintenance](maintenance.md)
- [Wiki: Troubleshooting](../wiki/Troubleshooting.md)
