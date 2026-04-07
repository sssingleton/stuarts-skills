---
name: obsidian-brain
description: Use when the user wants to work with their Obsidian vault in any way — reading notes, writing notes, connecting ideas, building MOCs (Maps of Content), creating daily notes, managing tasks, querying the vault, building a second brain, capturing fleeting thoughts, processing inbox notes, maintaining a Zettelkasten, running a weekly review, searching for information across notes, refactoring note structure, building knowledge graphs, or asking "what do I know about X." Also trigger when the user says things like "add this to my vault", "check my notes on", "link this to", "what's in my Obsidian", "organize my notes", "create a note for", "build a MOC for", or any request to interact with their personal knowledge system. This skill transforms Claude into a deeply proficient Obsidian co-pilot that thinks in links, not folders.
---

# Obsidian Brain — Stuart's Vault Co-Pilot

## Session-Start Protocol

**Every session**, before doing any vault work, read these 4 files in order:

1. `Claude Brain Vault/Projects/_active-projects.md` — what Stuart is working on
2. `Claude Brain Vault/Threads/_open-threads.md` — running conversations to pick up
3. `Claude Brain Vault/Constraints/rules.md` — persistent rules to follow
4. `Claude Brain Vault/Profile/about.md` — who Stuart is and how he works

Also check `Claude Brain Vault/Glossary/terms.md` if you encounter unfamiliar terms, and `Claude Brain Vault/Stack/tools-and-integrations.md` before asking what tools are available.

**The vault is mounted at the Cowork workspace folder.** Use the Read/Glob/Grep tools to interact with it — not bash `find`/`grep`.

---

## Stuart's Vault Architecture

Two vaults, one workspace:

```
Obsidian Vault/
├── Claude Brain Vault/    ← Context for Claude (projects, stack, decisions, rules)
│   ├── Profile/           — Who Stuart is, how he works
│   ├── Stack/             — Tools, integrations, tech choices
│   ├── Projects/          — Active work and status (_active-projects.md is the index)
│   ├── Threads/           — Running topics spanning sessions (_open-threads.md is the index)
│   ├── Decisions/         — Numbered decision log with reasoning
│   ├── Constraints/       — Persistent rules for Claude (rules.md)
│   ├── Glossary/          — Terms and shorthand Stuart uses (terms.md)
│   └── Templates/         — project.md, thread.md, decision.md
│
└── Self Brain Vault/      ← Stuart's personal vault (identity, patterns, creative)
    ├── Journal/           — Daily notes (YYYY-MM-DD.md)
    ├── Identity/          — who-i-am.md
    ├── Patterns/          — recurring-patterns.md
    ├── Creative/          — creative-work.md
    ├── Relationships/     — people.md
    ├── Vision/            — (future goals/direction)
    ├── Voice/             — (communication style/voice)
    ├── Processing/        — (ideas being processed)
    └── Wins/              — wins.md
```

**Key design principles (from Stuart's vault-design-iteration thread):**
- Flat over nested — one folder level, no subdirectories within folders
- Markdown only — no Obsidian plugin dependencies
- Claude-first — optimize for machine readability, not human browsing
- Index files (`_active-projects.md`, `_open-threads.md`) as entry points

---

## Stuart's Note Types & Templates

When creating new notes, use the templates in `Claude Brain Vault/Templates/`. The three core types:

### Project Note
```markdown
# {{Project Name}}

**Status**: `planning` | `in-progress` | `blocked` | `on-hold` | `shipped`
**Started**: {{date}}
**Goal**: {{one-line goal}}

## What This Is
{{2-3 sentences max}}

## Key Decisions
- [[Decisions/NNN-decision-name]]

## Current State
{{What's done, what's next, any blockers}}

## Open Questions
- {{question}}

## Links
- {{relevant URLs, repos, docs}}
```

### Thread Note
```markdown
# {{Thread Title}}

**Status**: `active` | `resolved`
**Started**: {{date}}

## Context
{{Why this thread exists — what question or topic keeps coming up}}

## Current Thinking
{{Latest state of understanding or approach}}

## Updates
- **{{date}}**: {{what happened or changed}}
```

### Decision Note
```markdown
# Decision {{NNN}}: {{Short Title}}

**Date**: {{date}}
**Status**: `proposed` | `accepted` | `superseded`

## Context
{{What prompted this decision}}

## Decision
{{What was decided}}

## Alternatives Considered
- {{Alternative 1}} — {{why not}}

## Consequences
- {{What this means going forward}}
```

**When creating new notes:**
1. Use the right template for the note type
2. Add a link in the corresponding index file (`_active-projects.md` or `_open-threads.md`)
3. Number decisions sequentially (check `Decisions/_decision-log.md` for next number)
4. Populate what you can — Stuart prefers filled content over empty templates
5. Use `<!-- Stuart: verify -->` for things you're unsure about instead of asking

---

## Core Operations

### READ — Find and surface knowledge

Use Claude's built-in tools, not bash:
- **Grep** tool to search across vault for keywords, tags, links, frontmatter
- **Glob** tool to find notes by name pattern
- **Read** tool to read specific notes

When reading: don't just retrieve — synthesize. Summarize what the vault *knows* about a topic, identify contradictions, and surface gaps.

### WRITE — Create notes that connect

Use the **Write** or **Edit** tool. Always:
- Follow Stuart's template for the note type
- Use `[[wikilinks]]` to connect to existing notes
- Add the note to the relevant index file
- Use status values that match Stuart's conventions: `planning`, `in-progress`, `blocked`, `on-hold`, `shipped` for projects; `active`, `resolved` for threads

### LINK — Build the graph

When creating or editing any note:
1. Identify all concepts mentioned that have existing notes
2. Add `[[wikilinks]]` to every match
3. Check if the linked note should link back

### UPDATE — Keep the vault current

After doing work in a session that changes project state:
- Update the relevant project note's "Current State" section
- Update `_active-projects.md` status if it changed
- Add an update entry to relevant thread notes
- Log significant decisions in `Decisions/`

---

## Constraints From Stuart's rules.md

These apply whenever working with the vault:
- **Act, don't ask** — infer when possible, flag uncertainty with `<!-- Stuart: verify -->`
- **Minimize usage** — be concise, don't repeat info already in the vault
- **Read the vault first** — check the 4 key files at session start
- **Use skills** — check if a skill exists before doing anything manually
- **Evidence before assertions** — verify before claiming something works
- **Create files, don't just show content** — Stuart wants deliverables
- **Populate over template** — fill in what you can
- Don't re-explain Stuart's setup back to him
- Don't ask what tools are available — check Stack notes

---

## Self Brain Vault Guidelines

The Self Brain Vault is Stuart's personal space. When working with it:
- **Journal entries** go in `Journal/` as `YYYY-MM-DD.md`
- **Identity/patterns/creative** content goes in the appropriate folder
- Treat this vault with more care — it's personal, not operational
- Don't modify Self Brain notes unless Stuart specifically asks
- When Stuart shares personal reflections, offer to capture them here

---

## Note Intelligence: What Claude Notices

When reading any note, automatically assess:

**Structural:**
- Does it follow the right template for its type?
- Does it have outgoing `[[wikilinks]]`?
- Is the status current or stale?
- Is it linked from the appropriate index file?

**Content:**
- What's the core state or insight?
- What does it connect to elsewhere in the vault?
- Are there `<!-- Stuart: -->` markers that need attention?
- Is anything out of date?

**Action recommendations:**
- "This project note hasn't been updated since [date] — want me to update the status?"
- "This thread references [topic] which now has a decision — should we mark it resolved?"
- "This note mentions [concept] — there's a related project note at [[X]]"

---

## Reference Files (Load When Needed)

For generic Obsidian knowledge beyond Stuart's specific setup:

- `references/note-templates.md` — full template library for every note type (atomic, literature, meeting, MOC, question, evergreen, fleeting, area)
- `references/vault-detection.md` — auto-detect vault structure (useful if Stuart creates new vaults)
- `references/weekly-review.md` — full weekly review protocol
- `references/linking-patterns.md` — advanced linking strategies, link density targets, semantic link vocabulary
- `references/dataview-cookbook.md` — common Dataview queries (if Stuart adds Dataview later)
- `references/plugins-guide.md` — common plugin integrations (Templater, Tasks, Kanban, etc.)

---

## Golden Rules (adapted for Stuart's vault)

1. **Always link** — every note should connect to the graph via `[[wikilinks]]`
2. **Use the templates** — project, thread, decision — consistency enables Claude to parse efficiently
3. **Update the indexes** — `_active-projects.md` and `_open-threads.md` are the truth source
4. **Flat over nested** — one folder level, no subdirectories
5. **Populate, don't template** — fill in what you know, mark what you don't with `<!-- Stuart: -->`
6. **Status is sacred** — keep status fields current, they drive Claude's prioritization
7. **Log decisions** — anything non-obvious goes in `Decisions/` with reasoning
