# FDE Owner v2 — one Claude Code skill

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

`plan` is an alias for auto/design planning. No argument defaults to read-only auto discovery. The skill is manually invoked, does not install integrations, and needs no additional packages. It is an instruction set, not an autonomous service or a guarantee of compliance. Access to internal sources and command execution depends on approved host configuration. No company data is included. Do not bypass permissions.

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
