# Claude design setup

Skills and agents that help Claude Code design well: social posts, brand work, posters, slides, websites and app screens. Install only the parts you want, then make it your own.

## The easy way: let Claude set it up

1. Install [Claude Code](https://claude.com/claude-code) and sign in.
2. Download this repo: **Code → Download ZIP**, then unzip it. If you use git, clone it instead, so you can get updates later.
3. Open the folder in Claude Code.
4. Copy the setup prompt from [PROMPT.md](PROMPT.md) and paste it in.

Claude asks about you and your brand, installs the right packs and makes a test design.

## The manual way

**Windows**, in PowerShell inside this folder:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Packs design
```

**Mac or Linux**, in a terminal inside this folder:

```bash
bash install.sh design
```

Restart Claude when it finishes. Skills you already have are left alone.

## Packs

| Pack | What it covers | Skills |
|---|---|---|
| `design` | Graphics, brand, posters, social posts, slides, websites, app screens | 103 |
| `motion` | Animation, 3D and motion graphics | 38 |
| `ai-media` | AI images, video, voice and music. Most need a paid API key from the service they use | 48 |
| `marketing` | Copywriting, SEO, ads, launches and sales | 73 |
| `code` | Everything else: programming, business and team skills | 275 |

Start with `design`. Claude reads the name of every installed skill in each chat, so installing all 537 makes it slower to pick the right one. To add more later, run the installer again:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Packs design,motion
```

```bash
bash install.sh design motion
```

## Make it yours

[CUSTOMIZE.md](CUSTOMIZE.md) shows how to add your brand, change a skill, choose your own packs and undo things.

## Good to know

- **Connectors aren't included.** Canva, Figma, Google Drive and similar tools belong to each person's account. Add them in Claude under Settings → Connectors.
- **Two skills need one more step.** Run `npm install` in `~/.claude/skills/stageshow`, and in `~/.claude/skills/threads-carousel/template`, before you use them. This needs Node.js.
- **The automatic design check** comes from the `impeccable` skill, which reviews design files as Claude edits them. On a Mac it downloads its own program the first time it runs.
- **Canva, Remotion, Next.js and Better Auth skills aren't included**, because their repos don't clearly allow republishing. Canva and Remotion have plugins in Claude's plugin directory.
- **Most skills were written by other people.** [CREDITS.md](CREDITS.md) lists the authors and licences. Check the licence of a skill before you sell or republish it.
