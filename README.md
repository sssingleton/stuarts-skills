# Stuart's Skills

Hand-built skills for the **Claude desktop app**. Live at https://skills.stuartsingleton.com

## Format

Every file in `downloads/` is a `.skill` — a zip with `SKILL.md` at its **root**.
That is the format the Claude app's skill installer expects.

**Do not repackage these as plugins.** A `.claude-plugin/plugin.json` + `skills/<name>/`
layout is a *Claude Code plugin*, not a skill, and the desktop app will not install it.
The April 2026 release shipped in that layout and none of the downloads worked.

## Install

1. Download a `.skill` file.
2. Claude desktop → **Settings › Capabilities** (not Plugins).
3. Upload the file.

Claude Code users: unzip into `~/.claude/skills/<skill-name>/` so `SKILL.md` sits
directly inside that folder.

## Contents

21 skills across 6 categories — music industry, business & money, development,
thinking & strategy, focus & mind, knowledge & memory.

Only skills authored by Stuart are published here. Skills built on third-party
engines or catalogs (ui-ux-pro-max, public-apis, marketing-seo, web-fetch-tool)
are deliberately excluded.

## Rebuilding a package

    cd <skill-source-folder>
    zip -r9 ../downloads/<skill-name>.skill . -x '.*' '*/.*'

Verify before shipping: the zip must list `SKILL.md` at the root, contain no
`.DS_Store` or `__MACOSX`, and every `references/...` path mentioned in `SKILL.md`
must actually exist in the archive.
