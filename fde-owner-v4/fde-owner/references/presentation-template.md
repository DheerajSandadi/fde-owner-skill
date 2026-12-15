# Slide specification and optional PowerPoint builder

Use an approved authoring tool if available. The bundled builder is a local, deliberately simple fallback that makes editable text, shapes, flow diagrams and comparison cards; it is not a full design or chart engine. Requires Python 3 and approved python-pptx (tested with 1.0.2). Do not install packages without permission.

Locate `scripts/build_deck.py` relative to the installed skill directory, not the application repository. Save the slide spec JSON in the approved output folder. Use explicit paths. Example (macOS/Linux; adapt paths and interpreter for Windows):

```bash
python3 "$HOME/.claude/skills/fde-owner/scripts/build_deck.py" "/approved/path/deck.json" "/approved/path/meeting-presentation.pptx"
```

The script refuses existing output paths, does not open a browser, run application code, read credentials or use the network. It optionally loads a PNG/JPEG from the spec directory or a subfolder. Review all screenshots for sensitive information first. `--no-notes` creates a separate notes-free copy from the same JSON; this is not a general metadata sanitizer. Run it against a different output filename.

## JSON schema by example (fictional; not a real project)

```json
{
  "title": "Approval workflow review",
  "subtitle": "Illustrative example",
  "slides": [
    {"layout":"title","title":"Approval workflow review","subtitle":"Proposed design • illustrative example","notes":"Today I will walk through a fictional workflow to illustrate the design approach."},
    {"layout":"bullets","title":"What we need to clarify","bullets":["Confirm who approves requests","Define the rejection and resubmission rules"],"notes":"Before implementation, I would confirm these two business rules."},
    {"layout":"flow","title":"Proposed workflow","steps":["Submit request","Validate fields","Review decision","Record outcome"],"caption":"Proposed • not verified","notes":"The proposed workflow starts with a request and ends with a recorded decision."},
    {"layout":"compare","title":"Two possible approaches","columns":[{"heading":"Extend existing service","bullets":["Reuse existing interfaces","Check coupling"]},{"heading":"Separate service","bullets":["Isolate responsibilities","Adds operational overhead"]}],"notes":"These are illustrative options. I would choose based on verified constraints."},
    {"layout":"image","title":"Verified screen (if available)","image":"images/approved-screen.png","caption":"Test environment","notes":"Describe only the approved screenshot and its verified behavior."}
  ]
}
```

Omit the image slide if no approved screenshot exists, or use a bullets slide with a clearly labeled capture requirement. Title max 75 chars; subtitle max 110; notes required for every slide; bullets 1–5, max 95 chars each; flow 2–5 steps, max 32 chars each; compare exactly two columns, heading max 40 and 1–3 bullets max 65 each; captions max 110. Split dense slides rather than shrinking type. `image` must be a relative path inside the spec directory and point to PNG/JPEG. Use `title`, `bullets`, `flow`, `compare`, or `image` layout. The renderer is not a substitute for visual review. If any limits are exceeded, revise the spec; do not cut off material silently.

## Markdown fallback

Use `# Deck title`, then `## Slide N — takeaway` with `Audience content`, `Visual description or labeled placeholder`, `Read-aloud notes`, `Time`, and `Private evidence IDs` subsections. Keep private IDs outside the shareable slide text. Provide complete content even without PowerPoint tooling.
