# Installation

## What to install

Install the folder `skills/video-creation-manager/` from the repository. It contains `SKILL.md`, `references/`, `assets/`, and `scripts/select_skills.py`. The archive `dist/video-creation-manager.skill` is the same skill packaged as a ZIP file.

## Compatibility summary

Official loading paths below were checked on **2026-12-14**.

| Environment | Status | Loading location and invocation |
|---|---|---|
| Claude Code | Verified against [Claude Code docs](https://code.claude.com/docs/en/skills) | Personal: `~/.claude/skills/video-creation-manager/`; project: `.claude/skills/video-creation-manager/`; invoke `/video-creation-manager`. |
| Codex (CLI/IDE) | Verified against [Codex docs](https://learn.chatgpt.com/docs/build-skills) | Repository: `.agents/skills/video-creation-manager/`; user: `$HOME/.agents/skills/video-creation-manager/`; select with `/skills` or a `$` mention. |
| Other Agent Skills clients | Format-level compatibility | Follow the client's instructions for loading a folder with `SKILL.md`; see [Agent Skills](https://agentskills.io). |
| Direct `.skill` import | Client-dependent, not universally verified | Use only if your client supports importing `.skill` ZIP bundles; otherwise install the folder. |

## Claude Code

From the repository root:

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

For project scope, copy the folder to `.claude/skills/video-creation-manager/` in your project. If the skill does not appear, reload skills or restart the session.

## Codex

Codex documentation lists repository skills in `.agents/skills/` and user skills in `$HOME/.agents/skills/`.

```bash
# User-level install (macOS or Linux)
mkdir -p "$HOME/.agents/skills"
cp -R skills/video-creation-manager "$HOME/.agents/skills/video-creation-manager"

# Repository-level install
mkdir -p .agents/skills
cp -R skills/video-creation-manager .agents/skills/video-creation-manager
```

Codex detects changes automatically; restart it if needed. Select the skill with `/skills` or a `$` mention.

> The selector's `--check-installed` flag scans `~/.codex/skills` as well as the `.agents` and Claude folders. For Codex installs, prefer the documented `.agents/skills` locations and pass `--skills-dir` for custom folders.

## Validate the installation

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --validate
```

Expected output:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

Run a sample brief:

```bash
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png
```

Use `python` instead of `python3` on Windows systems where only `python` is available. The selector needs Python 3 and uses only the standard library.

## If direct archive import is needed

Test the archive first:

```bash
python3 -m zipfile -t dist/video-creation-manager.skill
```

If your client cannot import `.skill` files, extract the archive and copy the extracted `video-creation-manager/` folder into your skills directory.

## Next steps

- Read [Dependencies and Prerequisites](Dependencies-and-Prerequisites) before production.
- Learn invocation and selector options in [Usage](Usage).
- Return to [Home](Home).
