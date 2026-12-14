# Changelog

All notable changes to the Video Creation Manager repository package are recorded in this file.

## Initial release — 2026-12-14

### Added

- Initial public repository package for the **Video Creation Manager** Agent Skill, developed in **2026**.
- Root documentation: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, and this changelog.
- Full documentation set under `docs/` covering architecture, installation, usage, dependencies and prerequisites, troubleshooting, maintenance, and link verification.
- Wiki-ready pages under `wiki/` for Home, Installation, Dependencies and Prerequisites, Usage, Architecture, Troubleshooting, and Maintenance.
- Browsable, byte-identical skill directory under `skills/video-creation-manager/` containing:
  - `SKILL.md`
  - `references/skill-registry.md` and `references/skill-registry.json`
  - `references/routing-matrix.md` and `references/routing.json`
  - `references/dependencies.md`
  - `references/quality-checklist.md`
  - `assets/production-plan-template.md`
  - `scripts/select_skills.py`
- Distributable archive `dist/video-creation-manager.skill`.

### Verified

- Archive integrity and SHA-256 hashes match the source bundle created on 2026-12-14.
- Selector validation passes: 62 skills, 14 routes, and 10 special cases.
- External and repository links are verified in [`docs/link-verification.md`](docs/link-verification.md).

### Notes

- No semantic version is declared in the skill's `SKILL.md` frontmatter. This entry records the initial repository release only.
- The skill bundle and extracted contents are unchanged from the source package. Documentation gaps found during review (for example, Python 3 missing from the bundled environment table) are documented in `docs/dependencies.md` rather than patched into the skill files.
- The repository is free and open source under the MIT License. Adoption, editing, and refactoring require no explicit permission beyond the license terms.
