# Gemini pass

- Video: https://www.youtube.com/watch?v=r2P1v64pM28
- Window: 01:38–04:01 at 1 fps
- Focus: exact install steps for Impeccable in Claude Code (commands, files, folders), how it is used on a new vs existing project, and what the detector flags
- Read on: 2026-10-19 11:13
- Model chain: gemini-3.8-flash, gemini-3.7-flash, gemini-3.6-flash, gemini-3.5-flash

---

# Sample 1 of 2 (gemini-3.8-flash, 16,389 tokens)

# The six-section build spec

## 1. Outcome
- A design review and steer system ("Impeccable") integrated into AI coding workflows (Claude Code and Codex) to eliminate common AI design anti-patterns ("slop") (01:38).
- For new projects, it sets up project structure (`PRODUCT.md`, `DESIGN.md`) via `/impeccable init` to steer code generation across agents (01:38, 03:51).
- For existing projects, it provides steering commands (`/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, `/impeccable quieter`) to iteratively detect and correct AI aesthetic defaults (01:38, 02:40).

## 2. Tools, services and versions
- Impeccable ("Version 4", 01:43) — web reference and agent design tool / command system (01:38).
- OpenAI Codex (app interface shown, version not specified, 03:30).
- Claude Code / Claude (mentioned on diagram at 01:38, 03:51; version not shown).
- Local web preview server (`http://localhost:4173`, 03:36).
- Canvas / whiteboard app (unnamed macOS drawing app, 01:38).

## 3. Steps, in order
1. **Explore Impeccable workflow modes on whiteboard** (01:38):
   - New Project workflow: run `/impeccable init`, generate `PRODUCT.md` and `DESIGN.md`, feed into Claude or Codex (01:38, 03:51).
   - Existing Project workflow: run commands on existing code including `/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, `/impeccable quieter`, `/impeccable layout`, `/impeccable colorize`, `/impeccable animate`, `/impeccable adapt` (01:38, 03:09–03:26).
2. **Review AI Slop Detector patterns** (02:04–02:45):
   - Open the "Slop" catalog page to inspect the 64 patterns / 59 detector rules (02:06).
   - Review 2022 aesthetic patterns flagged: purple gradients, glassmorphism, neon glow, low-contrast text (02:11).
   - Review 2026 aesthetic patterns flagged: AI beige / cream background, Inter font, Fraunces serif font, blinking cursor, decorative grid-line background, hero eyebrow / pill chips, side-tab accent borders, hairline borders with subtle shadows (02:18–02:40).
3. **Establish baseline (vanilla) generation in Codex** (03:29):
   - In Codex, submit the prompt: `Design a beautiful landing page for a modern fintech bank. DO NOT USE ANY SKILLS.` (03:36).
   - Verify generated landing page (named "Grain") served at `http://localhost:4173/` without Impeccable skills enabled to serve as the baseline comparison (03:36–03:50).
4. **Install Impeccable in Claude Code**:
   - Exact installation command, folder placement, configuration files, and terminal setup for Claude Code are not shown in this clip (01:38–04:01).

## 4. Inputs and settings
- Codex baseline prompt: `Design a beautiful landing page for a modern fintech bank. DO NOT USE ANY SKILLS.` (03:36, fixed by presenter's benchmark test).
- Local preview URL: `http://localhost:4173` (03:36, fixed by local dev server).
- New project init command: `/impeccable init` (01:38, fixed by Impeccable syntax).
- Existing project commands: `/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, `/impeccable quieter`, `/impeccable layout`, `/impeccable colorize`, `/impeccable animate`, `/impeccable adapt` (01:38, 03:09–03:26, fixed by Impeccable syntax).

## 5. Prerequisites the video assumes
- An installation of Codex desktop client and Claude Code (01:38, 03:30).
- Basic familiarity with AI agent workflows, prompt steering, and terminal execution (01:43).
- Setting a baseline: "That's why I'm creating a vanilla. So we have things to compare against." (03:58).

## 6. Failure points and gaps
- Exact installation steps (CLI commands, npm packages, repository clone, or prompt file locations for Claude Code or Codex) are not shown in this clip (01:38–04:01).
- How `/impeccable init` actually creates `PRODUCT.md` and `DESIGN.md` in the project directory is shown only as a diagram, not executed in a terminal (01:38, 03:51).
- The execution of `/impeccable polish` or `/impeccable critique` within an actual terminal or agent chat is demonstrated via web mockups and slides rather than live execution in this segment (01:43–03:28).

---

# Sample 2 of 2 (gemini-3.8-flash, 16,663 tokens)

## 1. Outcome

- Demonstrates the Impeccable design system website and explains how its detector flags AI slop patterns (01:43 - 02:44).
- Shows how slash commands like `/impeccable polish` clean up common AI design defaults (01:44 - 02:03).
- Generates a baseline "vanilla" fintech bank landing page ("Grain") in Codex without using skills to serve as a comparison before applying Impeccable (03:29 - 04:01).

## 2. Tools, services and versions

- Impeccable (landing page states: `Version 4 is here`, 01:43).
- Impeccable detector covering `59 rules across source and rendered pages` and `64 patterns` (02:06).
- Codex (desktop application interface shown at 03:30).
- Claude Code (referenced on whiteboard diagram at 01:38 and spoken at 03:54; interface not shown).
- Excalidraw / digital whiteboard tool (shown at 01:38, 03:51).
- Web browser running local preview server at `http://localhost:4173/` (03:41).

## 3. Steps, in order

1. Presenter outlines the workflow differences between a "New Project" and an "Existing Project" on the whiteboard (01:38).
2. For an existing project, commands listed are `/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, and `/impeccable quieter` (01:38).
3. Exact installation steps (commands, packages, or directory placement) for Impeccable in Claude Code: `not shown` in this clip (01:38 - 04:01).
4. On the Impeccable web app, presenter navigates to the "Slop" section (`02:06`) to showcase AI-generated UI flaws across different years (`2022` vs `2026`).
5. Presenter inspects catalogued AI slop patterns under Visual Details, including `Decorative grid-line background`, `Border accent on rounded element`, `Side-tab accent border`, and `Hairline border with wide shadow` (02:38).
6. Presenter navigates through the Impeccable design vocabulary commands (`/impeccable craft`, `shape`, `critique`, `audit`, `typeset`, `layout`, `colorize`, `animate`, `delight`, `bolder`, `quieter`, `overdrive`, `distill`, `clarify`, `adapt`, `polish`, `optimize`, `harden`) (02:45 - 03:26).
7. In Codex, presenter inputs the prompt: `Design a beautiful landing page for a modern fintech bank. DO NOT USE ANY SKILLS.` (03:36).
8. Codex generates the baseline unstyled application (`Grain`) without any design skills applied (03:41 - 03:50).
9. Presenter switches back to the whiteboard to illustrate running a new project baseline using `/impeccable init` to generate `PRODUCT.md` and `DESIGN.md` across Claude and Codex (03:51 - 04:01).

## 4. Inputs and settings

- Whiteboard existing project commands: `/impeccable critique`, `/impeccable bolder`, `/impeccable polish`, `/impeccable distill`, `/impeccable quieter` (01:38, fixed by tool).
- Whiteboard new project init command: `/impeccable init` (01:38, 03:51, fixed by tool).
- Whiteboard generated files: `PRODUCT.md`, `DESIGN.md` (01:38, 03:51, fixed by tool).
- Codex prompt: `Design a beautiful landing page for a modern fintech bank. DO NOT USE ANY SKILLS.` (03:36, specific to presenter test).
- Local test host: `http://localhost:4173/` (03:41, specific to presenter setup).

## 5. Prerequisites the video assumes

- Codex is installed and running locally (03:30).
- Claude Code environment is planned/available (spoken at 03:54).
- Familiarity with AI-generated UI clichés ("AI slop") (02:06 - 02:29).

## 6. Failure points and gaps

- Exact CLI installation commands and file/folder setup for integrating Impeccable into Claude Code are `not shown` during this segment (01:38 - 04:01).
- The execution of `/impeccable init` in a terminal is not demonstrated; it is only represented conceptually as a whiteboard diagram (01:38, 03:51).
- Codex's actual generation process is bypassed directly to the completed output preview (03:40 - 03:43).
- The viewer must independently figure out how Impeccable slash commands are registered as skills inside Codex or Claude Code.
