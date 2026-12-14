# Contributing to Video Creation Manager

Thank you for improving Video Creation Manager. Contributions are welcome under the terms of the [MIT License](LICENSE): you may adopt, edit, and refactor the work without asking for explicit permission. By contributing, you agree that your contribution is provided under the same license.

## Before you start

- Read [`README.md`](README.md) and [`skills/video-creation-manager/SKILL.md`](skills/video-creation-manager/SKILL.md).
- Check existing issues and pull requests once the repository is hosted, so you do not duplicate work.
- Keep changes focused. Report unrelated defects separately instead of silently folding them into another change.
- Never include API keys, tokens, personal data, or machine-specific absolute paths.

## Repository layout and source-of-truth rule

- `skills/video-creation-manager/` is the browsable, byte-identical extraction of `dist/video-creation-manager.skill`.
- `dist/video-creation-manager.skill` is the unchanged source archive for this release.
- Do not edit only one copy. If you change skill content, update the `video-creation-manager/` folder, rebuild `dist/video-creation-manager.skill` so its root entry is `video-creation-manager/`, and confirm every extracted file matches the archive byte for byte.
- Changes to orchestration behaviour should first be made in the skill's own source bundle and then repackaged here. Documentation-only fixes do not require changing the skill.
- If you rebuild the archive, update the hash evidence in [`docs/link-verification.md`](docs/link-verification.md), [`CHANGELOG.md`](CHANGELOG.md), and any hash statements in the README.

## Updating skills, routes, or dependencies

The Markdown and JSON files must stay in step:

| Human-readable file | Machine-readable file |
|---|---|
| `skills/video-creation-manager/references/skill-registry.md` | `skills/video-creation-manager/references/skill-registry.json` |
| `skills/video-creation-manager/references/routing-matrix.md` | `skills/video-creation-manager/references/routing.json` |

When adding or changing a registered skill:

1. Confirm the skill exists and has been vetted. Do not invent skill names, slash commands, sources, or capabilities.
2. Update both registry files: slash command, triggers, role, source, remarks, dependencies, row count, `unique_skills`, and `data_rows`.
3. If routing changes, update both routing files and the Markdown tie-break, special-case, and detection-keyword sections.
4. Keep the role values within the seven allowed roles: `intake`, `producer`, `engine`, `effects`, `media`, `delivery`, `utility`.
5. Run the selector validation and a few sample briefs.
6. Update `docs/dependencies.md`, `docs/architecture.md`, `docs/usage.md`, relevant wiki pages, and `CHANGELOG.md` where behaviour or prerequisites changed.

## Validation checklist

Run these from the repository root with Python 3 available as `python3` (or `python` on Windows where `python3` is not installed):

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --validate
python3 skills/video-creation-manager/scripts/select_skills.py --brief "Make a 30 s product launch video for my app" --attachments logo.png
python3 skills/video-creation-manager/scripts/select_skills.py --help
python3 -m py_compile skills/video-creation-manager/scripts/select_skills.py
```

Expected validation result on this release:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

Also verify:

- Archive integrity: `python3 -m zipfile -t dist/video-creation-manager.skill` exits successfully.
- Hashes: every file under `skills/video-creation-manager/` matches the corresponding archive member, and `dist/video-creation-manager.skill` matches the source archive hash recorded in the docs.
- Documentation links: every relative link resolves to an existing file; every wiki link maps to a file under `wiki/`; every external URL returns a valid response.
- Author cross-references: every `https://github.com/etemigarba/...` URL is checked live through HTTPS and the GitHub API. Remove any URL that returns 404 or points to a missing page.
- No generated `__pycache__/` directories or `.pyc` files are staged.

## Documentation and wiki contributions

- Update both `docs/` and the corresponding `wiki/` page when a change affects users.
- Wiki pages use GitHub wiki link syntax such as `[Usage](Usage)` and `[Dependencies and Prerequisites](Dependencies-and-Prerequisites)`. Keep those targets aligned with the files in `wiki/`.
- Do not add links to this repository's GitHub issues, releases, or wiki until those URLs exist and have been verified.
- Record new or changed external links and their verification date in [`docs/link-verification.md`](docs/link-verification.md).
- Prefer plain language and attribute third-party claims to their source. Do not state that an external skill, service, or licence term has been independently verified when it has not.

## Pull requests

A useful pull request:

- Explains the problem and the change.
- Lists the validation commands run and their results.
- Calls out any change to the skill archive, registry, routes, prerequisites, or links.
- Keeps unrelated formatting churn out of the diff.

## Reporting defects

Once the repository is hosted, use its issue tracker for reproducible bugs and documentation fixes. For security issues, follow [`SECURITY.md`](SECURITY.md) instead of opening a public issue with exploit details.
