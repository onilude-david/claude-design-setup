# Make it yours

Put your changes in the `my` folder. Updates to this repo never touch it. You can edit the files yourself or ask Claude with the prompts in [PROMPT.md](PROMPT.md).

After any change, run the installer again and restart Claude.

| You want to | Do this |
|---|---|
| Use your colours, fonts and logo | Copy `templates/brand.md` to `my/brand.md` and fill it in |
| Set rules Claude always follows | Copy `templates/rules.md` to `my/rules.md` and edit it |
| Change how a skill works | Copy it from `skills/` to `my/skills/`, then edit `SKILL.md` in the copy. Yours is used instead |
| Add a new skill | Make `my/skills/<name>/SKILL.md` |
| Choose which skills install | Edit a list in `packs/`, or add your own, such as `packs/mine.txt`, with one skill name per line. Then install the pack called `mine` |
| Skip or add plugins | Edit `plugins.txt` |

## A skill is just a text file

```markdown
---
name: menu-post
description: Makes my weekly menu post. Use when I ask for a menu or a weekly special.
---

1. Ask me for this week's dishes and prices.
2. Make a 1080x1350 image using my brand file, with one large food photo.
3. Keep it to five dishes at most.
```

The `description` tells Claude when to use the skill, so write it the way you would ask.

## Get updates

If you cloned with git, run `git pull`, then install again with the update option:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Packs design -Update
```

```bash
bash install.sh --update design
```

The skills it replaces are moved to `setup-backup-<date>` inside your `.claude` folder.

## Keep your own copy online

To save your changes to GitHub, make your own **private** copy of this repo and push to that.

## Add the automatic design check

The installer adds this only if you had no `settings.json`. If you did, ask Claude: "Merge the hooks from settings.json in this folder into my ~/.claude/settings.json and keep everything else."

## Undo

- **Remove a skill:** delete its folder from `.claude/skills`.
- **Turn off your brand or rules:** delete the `@my-brand.md` or `@my-rules.md` line from `.claude/CLAUDE.md`.
- **Turn off the design check:** remove the `hooks` part of `.claude/settings.json`.

Your `.claude` folder is at `C:\Users\<you>\.claude` on Windows and `~/.claude` on Mac and Linux.
