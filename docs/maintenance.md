# Maintenance

## Source-of-truth files

| Artifact | Path | Rule |
|---|---|---|
| Skill folder (browsable) | `skills/video-creation-manager/` | Byte-identical extraction of the archive. |
| Skill archive (distributable) | `dist/video-creation-manager.skill` | Valid ZIP with top-level folder `video-creation-manager/`; for this release, SHA-256 `c0bc1377ee2a5e991d7c70ecd986b2835c28a703a477a3dbd4cad676bdf231a2`. |
| Documentation | `docs/` | Kept in sync with the skill and wiki. |
| Wiki source pages | `wiki/` | Copied to the GitHub wiki when publishing. |
| Link evidence | `docs/link-verification.md` | Updated after every link or content change. |

For this initial release, both skill copies are unchanged from the source bundle created on 2026-12-14. Do not edit the extracted copy to "fix" the skill without also rebuilding the archive and updating the hash evidence and changelog.

## Validation commands

Run from the repository root. Use `python3` or `python` as available.

```bash
# Registry and routing consistency
python3 skills/video-creation-manager/scripts/select_skills.py --validate
# Expected: PASS: 62 skills, 14 routes, 10 special cases.

# Selector help
python3 skills/video-creation-manager/scripts/select_skills.py --help

# Representative routing check
python3 skills/video-creation-manager/scripts/select_skills.py \
  --brief "Make a 30 s product launch video for my app" \
  --attachments logo.png

# Script syntax compilation
python3 -m py_compile skills/video-creation-manager/scripts/select_skills.py

# Archive integrity
python3 -m zipfile -t dist/video-creation-manager.skill
```

Remove any generated `__pycache__/` directory or `.pyc` files after compiling. They are ignored by `.gitignore` but should not be published.

## Updating skills, routes, and dependencies

The Markdown and JSON files must remain synchronised:

- `references/skill-registry.md` ↔ `references/skill-registry.json`
- `references/routing-matrix.md` ↔ `references/routing.json`

### Adding or changing a registered skill

1. Vet the skill first. For a new capability discovered through `find-skills`, read its `SKILL.md`, inspect scripts and network calls, check owner/install counts/last update, and obtain user approval before installing.
2. Update `skill-registry.json`:
   - Add or edit the skill object with `skill`, `slash`, `triggers`, `role`, `source`, `remarks`, `rows`, and `dependencies`.
   - Keep `slash` equal to `/` followed by the skill name unless a documented alias exists.
   - Update `unique_skills` and `data_rows` to match the merged table.
3. Update `skill-registry.md` with matching slash command, triggers, source, caveats, and section counts.
4. If routing changes, update `routing.json` and `routing-matrix.md`: primary producer, engine, required/optional support, delivery, keywords, special cases, tie-breaks, and known gaps.
5. Keep dependency notes consistent across `references/dependencies.md`, `docs/dependencies.md`, and `wiki/Dependencies-and-Prerequisites.md`.
6. Run `--validate` and sample briefs.
7. Update `CHANGELOG.md` and the repository description only if the change alters what the package does or how it should be described.

The validator checks role values, slash prefixes, registered references, count metadata, and presence in the Markdown registry. It does **not** compare every route row or keyword list between Markdown and JSON; do a manual parity check or extend your maintenance checks.

### Repackaging the archive

If skill files change intentionally:

1. Edit the source skill folder named `video-creation-manager/`.
2. Rebuild `dist/video-creation-manager.skill` so its root entry is `video-creation-manager/` and it contains the same files as `skills/video-creation-manager/`. On a Unix-like system with `zip`, from the directory containing `video-creation-manager/`:

   ```bash
   zip -r video-creation-manager.skill video-creation-manager
   ```

   On Windows, use any ZIP tool that preserves the `video-creation-manager/` top-level folder inside a `.skill` file, or Python's `zipfile` module.
3. Extract the rebuilt archive into `skills/video-creation-manager/` so the two copies match. Preserve directory entries if comparing full archive listings.
4. Recompute SHA-256 hashes for the archive and each extracted file, update the verification report, changelog, and any hash statements in the README.
5. Re-run validation and link checks.

## Link verification

Every change to documentation, wiki pages, or repository metadata requires a fresh link check.

### What to check

1. **External URLs:** every `http://` and `https://` target in Markdown files, including tables and wiki pages.
2. **Author repositories:** every URL under `https://github.com/etemigarba/` must be verified with both an HTTPS request and the GitHub API repository lookup. A 404 or missing page must be removed.
3. **Relative links:** confirm each target file exists relative to the linking file.
4. **Anchors:** confirm heading anchors exist in the target Markdown file.
5. **Wiki links:** links such as `[Usage](Usage)` must map to `wiki/Usage.md`; `Dependencies-and-Prerequisites` maps to `wiki/Dependencies-and-Prerequisites.md`.

### Method used for this release

- HTTPS `GET` with a normal browser user agent and redirect following; record final URL and HTTP status. Accept only final HTTP 200-level responses.
- GitHub API lookup for each `github.com/etemigarba/<repo>` URL to confirm the repository is public and exists.
- Local scan of Markdown links outside code blocks to verify relative targets, wiki targets, and anchor slugs.
- Standards pages that returned 403 or 404 to automated checks are cited by name without hyperlinks.
- Never link to this repository's GitHub issues, releases, or wiki until those remote URLs exist and have been verified. At packaging time the author account had no published repository matching this package name, so no such link is included.

Record every result in [`link-verification.md`](link-verification.md), including the date and final URLs. Re-run the check after the final edit because the report itself contains URLs.

## Publishing the GitHub wiki

GitHub wikis are stored separately from the main repository. The `wiki/` folder is the editable source for those pages.

1. Confirm the remote repository exists and its wiki is enabled.
2. Clone the repository's GitHub wiki (GitHub exposes it as a separate `.wiki.git` repository).
3. Copy the Markdown files from `wiki/` into the root of the wiki clone:
   - `Home.md`
   - `Installation.md`
   - `Dependencies-and-Prerequisites.md`
   - `Usage.md`
   - `Architecture.md`
   - `Troubleshooting.md`
   - `Maintenance.md`
4. Commit and push the wiki clone to its default branch.
5. Open the wiki home page and test every internal wiki link and external link.

The wiki pages link to each other with GitHub wiki page-name links, not relative `wiki/` folder paths. In the main repository, the README links to `wiki/*.md` so the files remain readable before publication.

No remote wiki or repository URL is hard-coded in these instructions because the repository may be published under a different final URL. Verify remote URLs live before adding any.

## Release checklist

- [ ] `select_skills.py --validate` passes with the expected counts.
- [ ] Archive integrity test passes.
- [ ] `skills/video-creation-manager/` matches archive members byte for byte.
- [ ] `dist/video-creation-manager.skill` hash matches the documented value (or the intentionally updated value).
- [ ] `README.md`, `docs/`, and `wiki/` agree on counts, prerequisites, and limitations.
- [ ] No secrets, machine-specific absolute paths, or placeholder files exist in public content.
- [ ] All links, including author repositories, are live and recorded in `docs/link-verification.md`.
- [ ] `CHANGELOG.md` records the change and year.
- [ ] No `__pycache__/`, `.pyc`, or temporary files are staged.

## Related documentation

- [Architecture and workflow](architecture.md)
- [Dependencies and prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Link verification report](link-verification.md)
- [Contributing](../CONTRIBUTING.md)
- [Wiki: Maintenance](../wiki/Maintenance.md)
