# Persistent project context

With permission use an approved local notes directory, e.g. `.fde/` within the repository or an approved private workspace. This directory is not automatically ignored by Git; ask the user to choose a permitted storage location and ensure sensitive notes are not committed/shared. Do not alter ignore files without permission. If notes cannot be written, return Markdown in chat. Never store secrets or unnecessary personnel/customer information. Keep work performance notes separate from shared project artifacts.

Suggested files (create only what is needed):
- `overview.md`: scope, repo/branch/commit, as-of date, business hypothesis, actors, responsibilities, current status, three next actions.
- `evidence.md`: claim ID, classification, claim, source path/line or command, confidence for inference, last checked, coverage and contradictions.
- `architecture.md`: system boundaries, key components, execution/data flows, integrations and failure paths.
- `requirements.md`: confirmed requirements, inferred rules, proposed acceptance criteria, unknowns, non-goals.
- `decisions.md`: dated decision, status (proposed/confirmed/superseded), alternatives, rationale, evidence and owner if known.
- `plan.md`: priority, task, expected outcome, dependencies, status, test evidence, blockers.
- `validation.md`: test command, environment, result, coverage and remaining risks.
- `meetings/YYYY-MM-DD-topic.md`: shareable script, private Q&A separately labeled, recap and decisions.

On resume: read overview then only relevant notes; compare recorded revision to current Git state (or relevant file content if Git absent); mark stale claims; re-investigate affected paths. Do not treat a new commit as proof every claim is stale or unchanged. Preserve prior decisions and append corrections. Never overwrite unrelated user notes. Summarize what changed. Track actual coverage (directories and workflows inspected, skipped, inaccessible). Limit note size to useful evidence rather than copying entire source files.

For manual work, maintain a separate approved documentation baseline with app revision, role/screen/task inventory, screenshot manifest, source evidence, validation status and manual version. On update, identify affected tasks and mark screenshots stale when screen/label/state changes. Do not place raw screenshots, customer data or private evidence in public/shareable bundles.

For presentations, retain an approved private baseline only when useful: audience, objective, source revision, slide IDs and evidence IDs, unresolved decisions, approved deck location and validation status. Mark a deck stale when relevant requirements or source evidence change. Keep rehearsal notes and candid Q&A separate from shareable materials.
