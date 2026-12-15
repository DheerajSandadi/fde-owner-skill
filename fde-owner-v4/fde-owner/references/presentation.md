# Presentation mode

Produce a meeting-ready presentation, not a long technical document pasted into slides. Preserve the core skill's read-only investigation, evidence and permission rules. No requirement to use a particular generation tool. Read `presentation-template.md` for the local builder contract and `meetings.md` for speaking guidance.

## Select a meeting type

| Submode | Storyline |
|---|---|
| default/auto | Identify audience, meeting objective and requested decision; select a suitable structure. |
| design | Business problem and success criteria → current state → options → recommendation and trade-offs → proposed architecture/data flow → implementation, tests and risks → decision. |
| architecture | System boundary → current components and interfaces → representative end-to-end flow → data, failure, security and operational concerns → known limitations. |
| takeover | Purpose and actors (label inferences) → inherited architecture and verified current state → coverage and unknowns → priorities and ownership boundaries → decision requests. |
| leadership | Executive takeaway → verified business outcomes or milestones → risks, dependencies → decision and next steps. No invented metrics. |
| demo | User problem → prerequisites → verified workflow steps → actual result → limitations and next steps. Use actual approved screenshots only. |
| training | Audience and learning goals → access/prerequisites → role-specific tasks → practice with approved test data → troubleshooting and support. |
| status | Actual completed work, in-progress work, blockers, next steps and decisions; no invented progress. |
| incident | Verified impact, timeline, evidence, mitigation, confirmed versus suspected cause, recovery/validation, prevention and open items. |
| review | Inspect supplied slides and notes; report factual gaps, narrative, readability, privacy and design issues. Do not overwrite original. |
| rehearse | Use current deck or outline; give read-aloud notes, time budget, likely questions, evidence-backed answers and optional interactive practice. |

## Workflow

1. Determine audience, objective, time slot, known project scope and output permission. If not specified use a short internal engineering review (5–7 minutes, roughly 6–8 slides); state assumptions. Ask only if a material blocker remains after investigation. Apply existing approved company template if supplied and feasible; otherwise use a clean neutral 16:9 style.
2. Read available sources: code, tests, Git, approved documents, meeting notes, prior decisions, manual baseline. For code-only work use discovery/takeover. For a proposed solution apply design workflow. Establish evidence IDs and source revision. Current state and future proposal must be distinguishable. Do not infer production use, customer goals, dates, project progress, savings or performance numbers as facts.
3. Draft a narrative with one central takeaway per slide. Put the decision or recommendation near the beginning when justified; place supporting details in appendix or notes. Select meaningful diagrams for architecture/workflows, comparison tables for real alternatives, charts only for verified or explicitly labeled illustrative numbers. Prefer editable native shapes. Explicitly label as-is vs proposed; do not imply a diagram is verified merely because it looks polished.
4. Compose every slide with an informative title, concise audience-visible content, meaningful visual if needed, and first-person natural spoken notes. Use short paragraphs, transitions, pronunciation or pause cues only when useful. Match speaking duration (~110–140 words/minute, adapt to user). Include what the user can honestly explain; distinguish investigated from implemented from tested. Never say 'I completed' unless actual completion and attribution are supported. Include a concise close and actual decisions needed.
5. Prepare private companion notes: a 30–60 second summary, full slide-by-slide script, likely technical/business questions with answers and evidence, safe responses to unknowns, key terms and 3 next priorities. Make it easy to read while presenting; no private performance commentary in the deck. Speaker notes are embedded in the working deck but are visible to anyone who opens that file; use only audience-safe language there. Keep candid rehearsal material separate. If asked to distribute, create a separate notes-free copy only with permission, and review all content; never send automatically.
6. Generate artifacts only in an approved destination. Prefer approved slide authoring tools with editable PPTX and embedded notes. If none is available, use optional bundled local Python builder if dependency and script execution are approved. No automatic installs or network calls. Use Markdown deck fallback if unavailable; never claim PPTX exists if not generated. Use real approved screenshots, cropped/redacted copies only, and label placeholders for missing visuals. No live changes or customer transactions to capture screenshots.
7. Validate: check slide count and notes presence, compare claims to evidence, verify dates/numbers and terminology, ensure diagrams show real or explicitly proposed relations, inspect rendering if tools are available for clipping, readability and alignment, check timing and confidentiality. Record checks actually performed and remaining review gaps. Never report visual QA if unable to render. Preserve originals and avoid overwrites.
8. Return output paths, short summary of story, duration estimate, verification/unknowns and top three actions. Do not bury the user in redundant content.

## Deliverables

- `meeting-presentation.pptx` (if supported) or `deck.md` with all slide content and notes.
- `speaker-notes.md`: numbered slide scripts and timings; optional one-page cheat sheet.
- `private-qa.md`: likely questions, grounded answers, evidence, fallback wording for unknowns.
- `evidence.md`: source/revision, slide ID, classification and citations, missing evidence.
- `validation.md`: structural and factual checks, visual review status, estimated duration, release/privacy status.
- Optional diagrams or approved screenshots in the same approved workspace. Use only relevant deliverables, not empty files.
