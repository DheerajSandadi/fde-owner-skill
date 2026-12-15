# FDE Owner v4 — one Claude Code skill

Install: copy the `fde-owner` directory (including `references`) into `<repo>/.claude/skills/` or `~/.claude/skills/` for personal use across repos. Replace the old skill only after backing up custom edits. Open Claude Code in the authorized repository and invoke `/fde-owner auto <task>`. If not listed, verify the directory and reload/restart the session. Official docs: https://code.claude.com/docs/en/skills

## Examples
- `/fde-owner discover I only have this codebase. Explain the business and technical flow, and prepare my meeting.`
- `/fde-owner takeover I inherited this project midway. My assignment is to improve the approval workflow.`
- `/fde-owner design Add an approval step; requirements are unclear.`
- `/fde-owner debug Investigate why requests fail after validation; do not edit yet.`
- `/fde-owner implement Apply the agreed design and run safe local tests.`
- `/fde-owner validate Review the current diff against the acceptance criteria.`
- `/fde-owner deliver Implement the approved change, validate, and prepare handover; no deployment.`
- `/fde-owner meeting Prepare a 60-second standup and 3-minute design discussion.`
- `/fde-owner recap Use the supplied meeting transcript to extract decisions and actions.`
- `/fde-owner resume Recover context, check changes, and give me three priorities.`
- `/fde-owner learn Teach me this project from scratch.`
- `/fde-owner prioritize I have multiple tasks and feel overwhelmed.`

`plan` is an alias for auto/design planning. No argument defaults to read-only auto discovery. The skill is manually invoked, does not install integrations, and needs no additional packages for its instruction-only modes. It is an instruction set, not an autonomous service or a guarantee of compliance. Access to internal sources and command execution depends on approved host configuration. No company data is included. Do not bypass permissions.

## User documentation (new in v3)
- `/fde-owner manual Create a comprehensive user manual; codebase is my only source.`
- `/fde-owner manual discover Map user screens and workflows.`
- `/fde-owner manual screenshots Capture steps in the approved test environment.`
- `/fde-owner manual update Update the existing manual for the current revision.`
- `/fde-owner manual validate Check every documented task and screenshot.`
- `/fde-owner manual quickstart Create a first-time user guide.`
- `/fde-owner manual release-notes Compare the specified release revisions.`
- `/fde-owner manual training Prepare a role-specific demo and exercises.`

Manual mode includes all 11 standard sections, evidence tracking, actual screenshots when approved browser tools are available, placeholders otherwise, and separate read-aloud meeting notes. DOCX output depends on available document tools; Markdown is the fallback. No browser, screenshot, or Word tooling is bundled. Never test against real business records without authorization. Keep generated project artifacts out of personal Git repositories.

## First run
Start with discover if only code exists; provide assignment if known. Read the brief and speaking notes, verify critical claims, then use design and implement only when scope is clear. Ask to save findings to an approved private notes location for continuity.

## Smoke checks (manual in your environment)
1. Run discover on a small repo with no docs: expect evidence, unknown business intent, no code changes, a spoken update.
2. Run takeover with a dirty working tree: expect preservation of changes and scoped investigation.
3. Run design with contradictory requirements: expect an explicit decision request, no edits.
4. Run meeting without progress evidence: expect no invented accomplishments.
5. Run validate with unavailable runtime: expect not-run status, not a pass.
6. Run resume with changed branch/commit: expect freshness check and updated assumptions.
7. Run deliver without production authorization: expect no deployment or push.
8. Give a transcript with tentative suggestions: expect no fabricated decisions or owners.

Package structure and YAML checked at creation; runtime behavior has not been tested in Claude Code. Review outputs before sharing or acting.

Manual smoke checks: code-only (draft, no invented images); browser unavailable (capture checklist); role denied (stop); unsafe submit (no action); stale screenshot (flag); missing support SLA (pending confirmation); Word tooling absent (Markdown); novice test not done (not publication-ready).

## Presentations (new in v4)

- `/fde-owner presentation Prepare a deck for my upcoming meeting.`
- `/fde-owner presentation design Explain the proposed solution to engineering leads.`
- `/fde-owner presentation architecture Walk through the system and data flow.`
- `/fde-owner presentation takeover Explain what I inherited and next steps.`
- `/fde-owner presentation leadership Summarize outcomes, risks and decisions.`
- `/fde-owner presentation demo Walk users through the app with verified screenshots.`
- `/fde-owner presentation training Teach new users the main workflows.`
- `/fde-owner presentation status Create a sprint or project progress review.`
- `/fde-owner presentation incident Explain the incident and corrective actions.`
- `/fde-owner presentation review Review an existing deck without replacing it.`
- `/fde-owner presentation rehearse Practice difficult questions using the deck.`

The skill includes an optional local PowerPoint generator `fde-owner/scripts/build_deck.py`. It creates editable 16:9 slides and embedded speaker notes from a JSON specification, using an already-installed `python-pptx` (tested with 1.0.2). It has no network operations. Inspect and approve the script and dependency under company policy before running. No automatic package installation. If a company-approved deck tool is available, use that instead when appropriate. Otherwise fall back to a complete Markdown deck and per-slide notes. See `references/presentation-template.md` for the schema and commands.

Never share a deck containing private notes without reviewing them. Keep evidence, candid Q&A, and sensitive data in separately approved storage. Do not commit generated work artifacts to a personal repository.

Presentation smoke checks: code-only takeover (separate inferred business goal from facts); missing metrics (no fabricated chart); no runtime (no invented screenshots); unavailable PowerPoint tool (Markdown fallback); unapproved output location (chat only); existing deck review (no overwrite); no customer approval (no deployment or live transaction).
