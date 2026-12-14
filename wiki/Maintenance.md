# Maintenance

## Keep the two skill copies identical

- `skills/video-creation-manager/` is the browsable copy.
- `dist/video-creation-manager.skill` is the ZIP archive with top-level folder `video-creation-manager/`.
- For the initial 2026 release, both are unchanged from the source bundle. The archive SHA-256 is `c0bc1377ee2a5e991d7c70ecd986b2835c28a703a477a3dbd4cad676bdf231a2`.

If skill content changes intentionally, update the source skill folder, rebuild the archive, re-extract it into `skills/`, and update hashes in the repository docs and changelog. Never edit one copy alone.

## Update registry and routing data

Markdown and JSON must stay in step:

- `references/skill-registry.md` ↔ `references/skill-registry.json`
- `references/routing-matrix.md` ↔ `references/routing.json`

When adding or changing a skill:

1. Vet it, confirm user approval if it is a new install, and install only through approved means such as `find-skills`.
2. Update both registry files: `skill`, `slash`, `triggers`, `role`, `source`, `remarks`, `rows`, `dependencies`, plus top-level `unique_skills` and `data_rows`.
3. If routing changes, update both routing files: primary, engine, required, optional, delivery, keywords, special cases, tie-breaks, and known gaps.
4. Update dependency documentation and the production plan template if needed.
5. Run validation and sample briefs.
6. Update the changelog.

### Validation commands

```bash
python3 skills/video-creation-manager/scripts/select_skills.py --validate
python3 skills/video-creation-manager/scripts/select_skills.py --help
python3 -m py_compile skills/video-creation-manager/scripts/select_skills.py
python3 -m zipfile -t dist/video-creation-manager.skill
```

Expected validation on this release:

```text
PASS: 62 skills, 14 routes, 10 special cases.
```

Remove generated `__pycache__/` directories before publishing.

## Repackage releases

From a parent directory containing `video-creation-manager/`:

```bash
zip -r video-creation-manager.skill video-creation-manager
```

Then extract the archive into `skills/` so the extracted files match archive members byte for byte. Record new SHA-256 hashes, update the repository verification report and changelog, and re-run all checks.

## Check links

For every documentation change:

- Check all external URLs with HTTPS and redirects; accept only valid final responses.
- Check every `https://github.com/etemigarba/...` URL with both HTTPS and the GitHub API; remove anything returning 404.
- Check relative links and anchors, and map wiki links such as `[Usage](Usage)` and `[Dependencies and Prerequisites](Dependencies-and-Prerequisites)` to their wiki files.
- Never link to this repository's GitHub issues, releases, or wiki URLs until they exist and have been verified.
- Record results and date in the repository's `docs/link-verification.md`.

## Publish wiki pages from the repository

The files in the repository's `wiki/` folder are the source for these pages. When updating:

1. Clone the GitHub wiki repository (it is a separate `.wiki.git` repository).
2. Replace its Markdown files with the updated files from `wiki/`.
3. Commit and push.
4. Open the wiki Home page and verify internal wiki links and external URLs.

Do not add a hard-coded remote wiki URL to these pages until the published URL is confirmed live.

## Release checklist

- [ ] Validation passes with current counts.
- [ ] Archive integrity and hashes verified.
- [ ] Extracted files and archive members match.
- [ ] Registry/routing Markdown and JSON agree.
- [ ] Docs, wiki, README, and changelog agree.
- [ ] No secrets, local absolute paths, or caches are present.
- [ ] All links verified and the verification report updated.

## Next steps

- [Architecture](Architecture)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
