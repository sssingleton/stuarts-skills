# Stuart's Skills

Custom skills for Claude (Cowork & Claude Code). Each skill is packaged as its own standalone plugin you can install individually.

## Categories

### Music Industry
Skills for music professionals — artists, producers, managers, and label owners.

| Skill | What it does |
|-------|-------------|
| [mixing-engineer](music-industry/mixing-engineer/) | Elite mixing & mastering advisor. EQ, compression, vocal chains, mix templates, plugin recommendations. |
| [music-lawyer](music-industry/music-lawyer/) | Music industry attorney. Reviews contracts, drafts agreements, explains copyright, royalties, and deal structures. |
| [music-marketing-genius](music-industry/music-marketing-genius/) | Full-stack music marketing. Release strategy, fan growth, playlist pitching, social media, artist branding. |

### Productivity
Skills for running your business and organizing your knowledge.

| Skill | What it does |
|-------|-------------|
| [finance-expert](productivity/finance-expert/) | Proactive virtual bookkeeper. QuickBooks automation, expense tracking, tax reminders, monthly reporting. |
| [obsidian-brain](productivity/obsidian-brain/) | Obsidian vault co-pilot. Reads, writes, links, and organizes notes using a second-brain methodology. |

### Design & Strategy
Skills for thinking clearly and building great interfaces.

| Skill | What it does |
|-------|-------------|
| [the-algorithm](design-and-strategy/the-algorithm/) | 5-step reasoning protocol. Question requirements, eliminate waste, simplify before executing. |
| [ui-ux-pro-max](design-and-strategy/ui-ux-pro-max/) | Design intelligence toolkit. Curated & combined from multiple sources, then edited. Searchable databases of styles, colors, fonts, charts, and UX guidelines. |

---

## How to Install a Skill

### Option 1: Upload in Cowork (easiest)
1. Download the skill folder you want (e.g., `mixing-engineer/`)
2. In Cowork, go to **Settings > Plugins**
3. Click **Upload plugin** and select the folder
4. The skill will appear in your conversations automatically

### Option 2: Load via Claude Code
```bash
claude --plugin-dir ./mixing-engineer
```

### Option 3: Copy the skill manually
Copy just the `skills/<skill-name>/` folder into your `.claude/skills/` directory:
```bash
cp -r mixing-engineer/skills/mixing-engineer ~/.claude/skills/
```

---

## Credits
Created by Stuart. Built with Claude.
