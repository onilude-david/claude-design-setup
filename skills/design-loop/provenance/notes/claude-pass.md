# Claude pass (local frames + transcript only)

Video A: "Use these 4 Claude Code Skills to improve your Designs and avoid AI Slop", Nick Automates, YouTube Short, 42 s, uploaded 2026-07-07. Transcript track is auto-dubbed German (`video.de-DE-orig.vtt`); on-screen text is English.
Video B: "Impeccable: The BEST Frontend Design Skill For CLAUDE & CODEX", lustoykov, 12:46, uploaded 2026-07-28. Window read: 1:38–4:01 (chapters "New projects vs existing projects" and "How Impeccable detects AI-looking UI"). English auto captions.

## 1. Outcome
- A: Claude Code with four extra design skills installed, so generated UI stops looking like default AI output (A 00:00–00:04). Nothing is built on screen; the Short names tools.
- B: Impeccable installed in a project; on a new project `/impeccable init` writes PRODUCT.md and DESIGN.md; on an existing project the presenter runs `/impeccable critique`, `bolder`, `polish`, `distill`, `quieter` (B 01:38, frame 1 slide).
- Triggered by slash commands typed in Claude Code or Codex (B 01:42 "You could write Impeccable /polish").

## 2. Tools, services and versions
- A 00:04: "Skill UI" (on screen at 00:12: terminal banner `SKILLUI`, command line `npx skillui --url https://notion.com/ --mode ultra`, tagline "Reverse-engineer any design system - No AI. No API keys. No cloud.", feature rows "Website crawling · Live URL + full CSS + DOM analysis", "Local dir scanning", "Git repo cloning", "Ultra mode · 7 scroll frames, keyframes, interactions", ".skill packaging · One ZIP, drop into Claude Code", "Zero API keys"; a version string `v1.0.2` is partly visible, unclear). Free, no key.
- A 00:14: "Impeccable" ("gives Claude real design taste from premium references"). Version not shown.
- A 00:21: "UI UX Pro Max" ("tell it what you're building, e.g. a mobile app or a SaaS, it picks the colour palette, fonts and design rules that fit"). Version not shown.
- A 00:31: "Playwright CLI" ("Claude opens a browser, screenshots the code it just wrote, and spots messy output or errors before you see them"). Version not shown.
- B 01:38 (frame 1): Impeccable, used in both Claude Code and Codex. B 02:04 (frame 15): impeccable.style site, nav "Home · Designing · Docs · Slop · Live", banner "Version 4 is here" (text small, partly unclear). Free/open source implied; plan not shown.

## 3. Steps, in order
1. A 00:00–00:04: presenter states Claude Code is bad at frontend design and names four skills. No install commands spoken.
2. A 00:12: on-screen terminal shows `npx skillui --url https://notion.com/ --mode ultra` (verbatim from frame; URL ends with `/`).
3. A 00:39–00:41: "comment Claude below and I'll send them to you" (lead magnet; no links shown).
4. B 01:38 (frame 1, slide titled "Impeccable"): left column "New Project": `/impeccable init` → `PRODUCT.md`, `DESIGN.md` → arrows to "Claude" and "Codex". Right column "Existing Project": `/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, `/impeccable quieter`.
5. B 01:42–01:59: presenter says `/impeccable polish` detects "this border", "the font", "the beige color" as typical of current AI output, then applies a cleaner result (before/after on the Impeccable site, not his project).
6. B 02:04–02:27: opens the "Slop" page on impeccable.style; it lists AI patterns by year (2022 purple gradients, low contrast; 2026 Inter font, cream/beige background, blinking cursor, grid background). Frame 27 shows a highlighted mock with flags like "overused font: Primary font: Inter" (small, partly unclear).
7. B 02:30–02:44: says Impeccable "writes skills that are both deterministic and non-deterministic to detect those patterns ... and actively work against them in a loop until it fixes them".
8. B 03:09–03:22: names `/impeccable layout`, `/colorize`, `/animate` as further commands.
9. B 03:30–04:03: test setup: asks Codex to "design a beautiful landing page for a modern fintech bank" with no skills, as a baseline, then will run the commands on existing projects. Install of Impeccable itself is not shown in this window.

## 4. Inputs and settings
- `--url https://notion.com/` (A 00:12): presenter's example; any site.
- `--mode ultra` (A 00:12): fixed flag name; the ultra mode needs a browser (frame text "7 scroll frames, keyframes, interactions").
- Prompt "design a beautiful landing page for a modern fintech bank" (B 03:35): presenter's test input.
- Slash commands `/impeccable init|critique|bolder|polish|distill|quieter|layout|colorize|animate` (B 01:38–03:22): fixed by the tool.

## 5. Prerequisites the video assumes
- Claude Code installed and working (A 00:00; B throughout).
- Node/npx available for `npx skillui` (A 00:12, implied by the command).
- A browser runtime for SkillUI ultra mode and for Playwright CLI (A 00:12, 00:31): not stated.
- Impeccable already installed in the project before `/impeccable ...` runs (B 01:38): the install step is not in this window.
- Codex CLI for the comparison half (B 03:32): optional.

## 6. Failure points and gaps
- A shows no install command for Impeccable, UI UX Pro Max or Playwright CLI; only SkillUI's command is on screen.
- A's "Skill UI" is spoken ambiguously; the frame spells it `SKILLUI` and the command is `npx skillui`.
- A's transcript is a German auto-dub; English wording of the presenter is inferred from the dub.
- B's window does not show where Impeccable is installed from (site, zip, npx) or how PRODUCT.md/DESIGN.md are reviewed after `init`.
- B 01:47–01:59: the polish before/after shown is the Impeccable site's demo, not the presenter's project.
- Not shown anywhere: how Playwright CLI is wired into Claude Code (skill, MCP or plain CLI), or how UI UX Pro Max is installed.
- A viewer would have to work out alone: install commands for three of the four tools; which skills conflict (Impeccable and UI UX Pro Max both pick palettes and fonts); the screenshot loop's exact prompt.
