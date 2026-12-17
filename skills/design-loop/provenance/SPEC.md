# SPEC: the four-skill design loop (from two videos)

Sources: A = Nick Automates Short R7CShvIxlGQ (42 s, 2026-07-07). B = lustoykov "Impeccable: The BEST Frontend Design Skill" r2P1v64pM28, window 1:38–4:01 (2026-07-28). Readers: Claude pass (frames + transcript, local) and Gemini (A: 1 sample, gemini-3.7-flash; B: 2 samples, gemini-3.8-flash).

## 1. Outcome
- CONFIRMED (A 00:00–00:38): Claude Code gains four design skills so its UI stops looking like default AI output: reverse-engineer a reference site's design system, apply curated design taste, pick palette/fonts/rules for the product type, and screenshot its own output to catch errors.
- CONFIRMED (B 01:38): with Impeccable, a new project starts with `/impeccable init` producing `PRODUCT.md` and `DESIGN.md`; an existing project runs `/impeccable critique`, `bolder`, `polish`, `distill`, `quieter`.

## 2. Tools, services and versions
- CONFIRMED (A 00:04–00:12): Skill 1 is SkillUI, run as `skillui --url https://notion.com/ --mode ultra` (Claude frame reads `npx skillui --url https://notion.com/ --mode ultra`; Gemini reads `skillui --url https://notion.com/ --mode ultra`). Flags match; the `npx` prefix is a CONFLICT (see below). Version on screen: Claude `v1.0.2` unclear, Gemini `v1.3.2`. CONFLICT.
- CONFIRMED (A 00:14): Skill 2 is Impeccable. No version shown in A.
- CONFIRMED (A 00:21): Skill 3 is UI UX Pro Max. No version or install shown.
- CONFIRMED (A 00:31): Skill 4 is Playwright CLI. No version or install shown.
- CONFIRMED (B 01:43, 02:04): Impeccable "Version 4", site impeccable.style with a "Slop" catalogue page.
- SINGLE SOURCE (gemini 2/2) (B 02:06): detector covers "59 rules" and "64 patterns". Claude frame 27 too small to read the counts.
- SINGLE SOURCE (gemini 1/1) (A 00:10): "Claude Code v0.2.11" and "Claude 3.7 Sonnet" shown in a terminal. Claude frames at 00:08–00:10 show only the presenter. Fluent line to doubt.
- SINGLE SOURCE (gemini 2/2) (B 03:36): local preview at `http://localhost:4173/`, page named "Grain".

## 3. Steps, in order
1. CONFIRMED (A 00:12; B 01:38): run SkillUI against a reference URL to get a DESIGN.md-style skill; for Impeccable on a new project run `/impeccable init`.
2. CONFIRMED (checked by running the tool, 2026-10-19): `cd <site>-design && claude` and the prompt "Build me a UI that matches this design system" are SkillUI's own "Next steps" output, printed after every run; Gemini read them from the terminal still at A 00:12, which the Claude frame sample cropped. Not a fabrication.
3. CONFLICT (A 00:15): Gemini: on screen `npx impeccable install`, "reload agent", `/impeccable init`, `/impeccable polish the pricing page`. Claude: frame 0015 is a near-blank white frame with a small pixel mascot; frame 0016 is a screenshot of a Ramp marketing page ("Meet the night shift. / Ramp HQ"). No commands visible. Check frames at 00:15–00:16.
4. CONFLICT (A 00:23): Gemini: prompt "Build a landing page for a pet grooming service. Playful and friendly style, with booking CTA." on screen. Claude: frame 0023 shows the presenter, caption "and it'll". Check frame at 00:23.
5. CONFIRMED (B 01:42–01:59): `/impeccable polish` flags a border, the font and a beige/cream colour as current AI defaults and rewrites them; the before/after shown is the Impeccable site's demo.
6. CONFIRMED (B 02:04–02:44): the Slop page lists patterns by year: 2022 purple gradients and low contrast; 2026 Inter, cream/beige background, blinking cursor, grid background. Gemini adds (SINGLE SOURCE gemini 2/2): Fraunces, glassmorphism, neon glow, eyebrow pill chips, side-tab accent borders, hairline border with wide shadow.
7. CONFIRMED (B 02:30–02:44): detection is both deterministic and model-based and runs "in a loop until it fixes them".
8. CONFIRMED (B 03:09–03:22): further commands `/impeccable layout`, `/colorize`, `/animate`. Gemini 1/2 also lists `/adapt`, `craft`, `shape`, `audit`, `typeset`, `delight`, `overdrive`, `clarify`, `optimize` from the docs page (SINGLE SOURCE gemini 1/2).
9. CONFIRMED (B 03:30–04:03): baseline test: ask Codex "design a beautiful landing page for a modern fintech bank" with no skills, then compare after Impeccable.
10. CONFIRMED (A 00:31–00:38): Playwright CLI lets Claude open a browser, screenshot what it just built and catch messy output or errors before the user sees them. How it is wired in: not shown.

## 4. Inputs and settings
- CONFIRMED: `--url <site>` and `--mode ultra` for SkillUI (A 00:12); the site is the presenter's example.
- CONFIRMED: `/impeccable init|critique|bolder|polish|distill|quieter|layout|colorize|animate` (B).
- SINGLE SOURCE (gemini 1/1): SkillUI output folder `notion-design` containing `DESIGN.md` and `notion-design.skill` (A 00:08). Not visible in Claude frames.
- CONFIRMED (B 03:36): baseline prompt "Design a beautiful landing page for a modern fintech bank" (Gemini adds "DO NOT USE ANY SKILLS." as on-screen text; Claude has it spoken only).

## 5. Prerequisites the video assumes
- CONFIRMED: Claude Code installed; Node/npx for SkillUI; Codex optional for the comparison.
- CONFIRMED: Impeccable already installed before any `/impeccable` command (install not shown in either video window).
- SINGLE SOURCE (claude): a browser runtime for SkillUI ultra mode and Playwright CLI (inferred from "7 scroll frames, keyframes, interactions" on the banner, A 00:12).
- CONFIRMED (A 00:39): the presenter's links are gated behind "comment Claude and I'll send them".

## 6. Failure points and gaps
- CONFIRMED: no install command is shown for Impeccable, UI UX Pro Max or Playwright CLI in either window.
- CONFIRMED: A's transcript is an auto-dubbed German track; English phrasing is inferred.
- CONFIRMED: B's polish demo is the product site's own example, not the presenter's project.
- SINGLE SOURCE (gemini 1/1): a "brand-guidelines.pdf / SKILL.md / Resources zip" setup at A 00:03. Claude frame 0005 shows a file icon `crabracadabra-brand-guidelines.zip`; the rest is not visible.

## Check these first
1. A 00:08: is there a terminal with `cd notion-design && claude`, or only the presenter? (Claude: presenter.)
2. A 00:15–00:16: is `npx impeccable install` on screen, or a blank frame then a Ramp screenshot? (Claude: blank, then Ramp.)
3. A 00:23: is a pet-grooming prompt on screen? (Claude: presenter.)
4. A 00:12: `npx skillui` vs `skillui`, and `v1.0.2` vs `v1.3.2`.

## Fluent lines to doubt
- Everything Gemini reports as "shown in terminal" in the Short (version strings, `cd ... && claude`, `npx impeccable install`, the polish prompt, the pet-grooming prompt). The Short is 42 s of talking head plus three stills; those lines match general knowledge of the tools, not the frames.
- Gemini's "59 rules / 64 patterns" and the extended 2026 pattern list for B: plausible from the site, unreadable in the frames.

## OPEN QUESTIONS
- How is Playwright CLI meant to be invoked from Claude Code in the presenter's setup: the `playwright-cli` skill, an MCP server, or plain Bash? Unanswered; the build uses the installed `playwright-cli` skill (0.1.22) and fails loudly if it is missing.
- Which reference site should SkillUI reverse-engineer for ZeViB? ANSWERED (user, 2026-10-19): none; ZeViB's DESIGN.md is the reference. SkillUI runs only when the user names a site, and then in `--mode ultra` (static mode returned 0 colours and 0 fonts on a JS-rendered site in the real run).
- When Impeccable and UI UX Pro Max both want to pick palette and fonts, which one wins? ANSWERED (user, 2026-10-19): UI UX Pro Max proposes; the user approves before anything changes; DESIGN.md is updated only after approval.
- What exact prompt does the presenter use for the screenshot-and-fix loop? Not shown; the build uses its own, labelled as such.
