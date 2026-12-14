# Installation

## What you are installing

Video Creation Manager is an Agent Skill folder:

```text
video-creation-manager/
├── SKILL.md
├── references/
├── assets/
└── scripts/select_skills.py
```

Install the folder from [`skills/video-creation-manager/`](../skills/video-creation-manager/SKILL.md). The file [`dist/video-creation-manager.skill`](../dist/video-creation-manager.skill) is the same skill packaged as a ZIP archive for distribution.

## Supported environments and verification status

Platform details below were checked against official documentation on **2026-12-14**. Other Agent Skills-compatible clients may work, but were not individually tested for this release.

| Environment | Status | How it loads skills |
|---|---|---|
| Claude Code | Documented path verified | Personal: `~/.claude/skills/<skill-name>/SKILL.md`; project: `.claude/skills/<skill-name>/SKILL.md`; invoke directly with `/skill-name`. See [Claude Code skills documentation](https://code.claude.com/docs/en/skills). |
| Codex (CLI and IDE extension) | Documented path verified | Repository skills under `.agents/skills/` (scanned from the working directory up to the repository root) and user skills under `$HOME/.agents/skills/`. Select via `/skills` or a `$` mention. See [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills). |
| Other Agent Skills clients | Format-level compatibility only | A skill is a folder containing `SKILL.md` with `name` and `description` metadata, plus optional scripts, references, and assets. Follow your client's docs; see the [Agent Skills overview](https://agentskills.io). |
| Direct `.skill` archive import | Not verified as a universal method | `dist/video-creation-manager.skill` is a valid ZIP with a top-level `video-creation-manager/` folder. If your client cannot import it, install the extracted folder from `skills/`. |
| Claude.ai web / ChatGPT web upload | Untested here | The bundled invocation rules mention Claude.ai slash-command use when the skill is installed there. Upload or enable the skill through your client's own interface; this repository does not prescribe an unverified upload flow. |

## Install for Claude Code

From the repository root, copy the skill folder into a personal or project skills directory.

**macOS, Linux, or Git Bash — personal install:**

```bash
mkdir -p ~/.claude/skills
cp -R skills/video-creation-manager ~/.claude/skills/video-creation-manager
```

**Windows PowerShell — personal install:**

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force "skills\video-creation-manager" "$HOME\.claude\skills\video-creation-manager"
```

**Project-scoped install:**

```bash
mkdir -p .claude/skills
cp -R skills/video-creation-manager .claude/skills/video-creation-manager
```

Claude Code picks up skill folder changes in watched skill directories; if the skill does not appear, reload skills from the client or restart the session. The skill name and folder name `video-creation-manager` produce the explicit command `/video-creation-manager`.

## Install for Codex

Codex loads repository skills from `.agents/skills/` and user skills from `$HOME/.agents/skills/` (on Windows, `%USERPROFILE%\.agents\skills`).

**User-level install (macOS or Linux):**

```bash
mkdir -p "$HOME/.agents/skills"
cp -R skills/video-creation-manager "$HOME/.agents/skills/video-creation-manager"
```

**Repository-level install:**

```bash
mkdir -p .agents/skills
cp -R skills/video-creation-manager .agents/skills/video-creation-manager
```

Codex detects skill changes automatically; restart it if a new skill does not appear. Select the skill with `/skills` or a `$` mention. The manager's own rules also use `/video-creation-manager` as its canonical command name and reserve `$skill-name` invocation for downstream skills marked "Codex: $ only" in the registry.

> **Note:** The selector's `--check-installed` flag scans `~/.codex/skills` in addition to the Claude and `.agents` folders. The Codex documentation checked for this release lists `.agents/skills` and `$HOME/.agents/skills`, so prefer those locations when installing for Codex and pass `--skills-dir` if you use a custom folder.

## Install for another Agent Skills client

1. Read your client's documentation for loading Agent Skills folders.
2. Copy the entire `skills/video-creation-manager/` folder into the client's skill directory. Keep the folder name `video-creation-manager`.
3. Ensure the client can read `SKILL.md` and the companion `references/`, `assets/`, and `scripts/` files.

## Using the packaged `.skill` archive

`dist/video-creation-manager.skill` is a ZIP archive. Inspect or extract it if your client accepts `.skill` bundles:

```bash
# List archive members
python3 -m zipfile -l dist/video-creation-manager.skill

# Test archive integrity (no output means success; a non-zero exit code means failure)
python3 -m zipfile -t dist/video-creation-manager.skill
```

If archive import is unavailable, extract it into a temporary location and install the extracted `video-creation-manager/` folder using the copy steps above. Do not rename files inside the skill folder.

## Verify the installation

From the repository root:

```bash
# Use python3 on Unix-like systems, or python on Windows if python3 is unavailable
python3 skills/video-creation-manager/scripts/select_skills.py --validate
```

Expected output:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

Also check the CLI help:

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --help
```

Then try the selector on a sample brief:

```bash
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png
```

## Selector prerequisite

The selector script requires **Python 3** and uses only the standard library. No `pip install` step is needed. This repository's verification environment used Python 3.12.10. Use `python3` where available; on Windows, `python` is often the correct command.

```bash
python3 --version
# or on Windows
python --version
```

The bundled `references/dependencies.md` omits Python from its environment-check table. This repository documents it here and in [`dependencies.md`](dependencies.md) without modifying the skill files.

## Updating or removing the skill

- **Update:** replace the installed `video-creation-manager/` folder with the new version from this repository, then re-run `--validate`.
- **Remove:** delete the installed `video-creation-manager/` folder from the skills directory. Restart the client if it does not drop the skill automatically.

## Troubleshooting

If the skill does not appear, does not trigger, or the selector cannot find a Python interpreter, see [`troubleshooting.md`](troubleshooting.md).

## Related documentation

- [Dependencies and prerequisites](dependencies.md)
- [Usage](usage.md)
- [Architecture and workflow](architecture.md)
- [Wiki: Installation](../wiki/Installation.md)
