# User manual structure

1. **Cover and version information:** verified application name, version, revision/date, owner/team, draft or approved status; change history table (version, date, change, author/approval if known). Unknown values: Pending confirmation. Include contents/navigation for longer manuals.
2. **Introduction:** what the app does, intended users, business problems, scope and non-goals. Plain language; distinguish inferred purpose pending confirmation.
3. **Getting started:** supported system/browser requirements, verified access request and permissions, approved login URL, first sign-in steps and expected result. Never include credentials. If URL is unknown, say so.
4. **Screen overview:** labeled real screenshot with legend, menus, buttons, navigation and screen purpose; placeholder and capture instructions if unavailable.
5. **Step-by-step tasks:** one section per common task, using template below. Group by role or business workflow. Include normal and relevant recovery paths.
6. **Roles and permissions:** matrix of role vs operation, allowed/denied/unknown, scope and permission request procedure if known; private evidence separately.
7. **Inputs and outputs:** accepted file formats, size/field constraints, required fields, date formats, validation, output/report/export content and safe sample where available. State unknowns rather than assume.
8. **Errors and troubleshooting:** exact observed error, condition/cause (confirmed or possible), corrective steps, retry/escalation conditions; do not advise destructive fixes or bypasses.
9. **FAQ:** use actual user questions when available; otherwise label as suggested FAQ. Evidence-backed plain answers.
10. **Glossary:** business terms and expanded abbreviations, app-specific definitions only when confirmed; avoid overgeneralization.
11. **Support and contact:** approved team/channel, ticket steps, information to include (redacted), response times only if confirmed. If unknown, pending owner confirmation.

## Task template
### [Task ID] [Verb + object]
Purpose: [user benefit].
Who can do this: [role or pending confirmation].
Before you start: [permissions, prerequisites, starting screen].
1. Click **[exact label]**.
   [Real annotated screenshot or explicit capture placeholder; caption and alt text.]
   Expected: [observable response].
2. Enter [synthetic/example value] in **[exact field]**.
   [Screenshot or placeholder.]
   Expected: [observable response].
Continue with one action per step; do not include fictional steps in the actual manual.
**When finished:** [observable end state, how to verify].
**If something goes wrong:** [safe recovery, cross-reference error section].

## Private validation record (not part of reader manual)
Task/step ID | requirement or claim | evidence | role/environment | expected | actual | status (pass/fail/not run) | screenshot ID | issue/owner
Independent novice tester: [name/date if provided]; can sign in, find controls, finish each task without coaching, recognize success, recover from common errors. Record ambiguities and retest corrections. Owner approval: pending until actually provided.
