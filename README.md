# Stuart's Skills

Hand-built skills for the **Claude desktop app**. Live at https://skills.stuartsingleton.com

## Format

Every file in `downloads/` is a `.skill` — a zip whose root is a single folder named
after the skill, with `SKILL.md` inside it (`<name>.skill` → `<name>/SKILL.md`).
That is the format Claude's skill uploader expects (Anthropic docs, Nov 2026).
The folder name must match the `name:` field in the frontmatter.

**Do not repackage these as plugins.** A `.claude-plugin/plugin.json` + `skills/<name>/`
layout is a *Claude Code plugin*, not a skill, and the desktop app will not install it.
The April 2026 release shipped in that layout and none of the downloads worked.

## Install

1. Download a `.skill` file.
2. Claude → **Customize › Skills** → `+` → **Create skill** → **Upload a skill**.
3. Pick the file. (Needs Code execution on in Settings › Capabilities.)

Claude Code: skills uploaded in the app sync when signed in to the same account.
Manual install: `unzip <name>.skill -d ~/.claude/skills/` (the zip already holds the folder).

## Contents

17 skills across 5 categories — knowledge & memory, focus & mind,
thinking & strategy, development, music industry.

Only skills authored by Stuart are published here. Skills built on third-party
engines or catalogs (ui-ux-pro-max, public-apis, marketing-seo, web-fetch-tool)
are deliberately excluded.
prompt-translator is written here but credits the pstack skills (MIT) it is based on;
its package carries that license.

## Rebuilding a package

    cd <parent-of-skill-folder>
    zip -r9 <repo>/downloads/<skill-name>.skill <skill-name> -x '*/.*'

Verify before shipping: `unzip -l` must show `<skill-name>/SKILL.md`, contain no
`.DS_Store` or `__MACOSX`, and every `references/...` path mentioned in `SKILL.md`
must actually exist in the archive.

## Before publishing: privacy pass

The account copies of these skills are tuned to Stuart's own setup. Public copies must not
carry personal details. Before shipping a package, strip: absolute paths or folder layouts
from his machines, machine names, email addresses, backend project IDs, function names and
schemas, agent names, and anyone else's name. Replace a hardcoded path with a placeholder
such as `<YOUR VAULT ROOT>`.

## Skill pages and share cards
Each skill has its own page at `skills/<slug>/` with an animated link preview (`og/<slug>-v1.png` plays where animated PNG is supported, `og/<slug>-v1.mp4` is the `og:video`). Both are generated from the cards in `index.html` plus `_site_build/content.json`.

After adding or editing a card: add its entry to `content.json`, give its title a link to `skills/<slug>/` like the others, then in `_site_build` run `npm i --no-save @fontsource/press-start-2p @fontsource/vt323` and `python3 build.py` (needs Pillow, fontTools, brotli, ffmpeg). Chat apps cache previews by URL, so bump `V` in `build.py` (and the home tags in `index.html`) when an image changes.
