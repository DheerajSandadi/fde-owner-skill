# Meeting preparation and notes

Generate natural first-person spoken English, short sentences, plain terms and clear transitions. No citations, markdown tables, stage directions or placeholders inside the ready-to-read script unless missing facts require a clearly marked slot. Put evidence and private notes separately. Never write "I implemented", "I validated", or "I spoke to" without evidence of the user's actual actions; for AI-assisted investigation use "Based on the repository review, my current understanding is...". Avoid invented metrics, deadlines, approvals and certainty. Use "I haven't verified that yet" when appropriate. Prefer honest confidence over defensiveness. Do not mention private manager feedback in shareable notes unless asked.

## Meeting pack
1. Opening: purpose and business problem in one or two sentences.
2. Standup: 30–60 seconds, roughly 60–120 words. What is known, progress actually made, next action, specific blocker/ask if any.
3. Walkthrough: 2–3 minutes, roughly 250–380 words, adapted to audience. Business context, current flow, gap, options, recommendation and rationale, validation, risks, decision needed, next step. If discovery only, substitute current understanding, evidence, unknowns and plan; do not invent a recommendation.
4. Optional detailed architecture script for technical review, organized by request/data flow and trade-offs.
5. Private cheat sheet: three facts to remember, one diagram or flow, key terminology, evidence paths, assumptions and likely follow-ups.
6. Anticipated Q&A: 5–8 relevant questions with short spoken answers, evidence and confidence separately. Include why this approach, alternatives, failure cases, testing, business impact, and remaining unknowns where relevant. If answer is unknown, say what was checked and how to resolve it.
7. Contextual questions: frame each as observation → uncertainty → decision needed; rank must-ask vs later. Example: "The handler currently retries three times. I couldn't find a confirmed business SLA. Should exhausted retries go to manual review or fail the request?" Only use specific details when supported.
8. Meeting close: confirm decisions, proposed next actions and owners/dates if known. Don't promise unapproved deadlines.

## Audience variants
Manager/1:1: ownership, concrete progress, measurable expectations, specific decisions and realistic next steps. For performance feedback, prepare neutral questions about observable success criteria and review cadence; never diagnose manager motives. Business stakeholder: explain user workflow, value and acceptance criteria without unnecessary technical details. Architecture review: trade-offs, interface contracts, failure modes, security, tests and rollback. Handover: what is known, missing context, dependencies and takeover plan. Incident: verified impact, current mitigation, unknowns and next update only if agreed.

## Recap template
Meeting/date (if known); attendees (if supplied); objective; confirmed decisions and rationale; proposals not yet agreed; actions with owner/date or unassigned; open questions; risks/dependencies; next checkpoint; short follow-up draft. Cite transcript timestamps or note sections when available. Do not attribute statements to guessed speakers or treat AI interpretation as agreement.
