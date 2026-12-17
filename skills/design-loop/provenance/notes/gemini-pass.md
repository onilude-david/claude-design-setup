# Gemini pass

- Video: https://www.youtube.com/watch?v=R7CShvIxlGQ
- Window: 00:00–00:42 at 1 fps
- Focus: the four Claude Code design skills named, in order, with any install source shown
- Read on: 2026-10-19 11:07
- Model chain: gemini-3.8-flash, gemini-3.7-flash, gemini-3.6-flash, gemini-3.5-flash

---

# Sample 1 of 1 (gemini-3.7-flash, 6,857 tokens)

## 1. Outcome

- A workflow where Claude Code uses four front-end design skills/tools to reverse-engineer design systems, apply curated design rules, generate styled UI kits, and visually verify rendered output (00:00 - 00:38).
- The skills allow Claude Code to match existing websites, avoid default AI aesthetic styling, select appropriate color palettes and typography, and screenshot browser views to self-correct visual or console errors (00:06 - 00:38).

## 2. Tools, services and versions

- Claude Code (version `Claude Code v0.2.11` shown in terminal at 00:10).
- Anthropic Claude 3.7 Sonnet / Claude 3.5 Sonnet (model tier shown as `Claude 3.7 Sonnet` / `Claude Pro` at 00:10).
- Skill #1: `skillui` (`KILL UI` v1.3.2 shown in CLI output at 00:06).
- Skill #2: `/impeccable` (npm package `impeccable` run via `npx` at 00:15).
- Skill #3: UI UX Pro Max (version not shown; 00:22).
- Skill #4: Playwright CLI (version not shown; 00:31).

## 3. Steps, in order

1. **Skill #1 (`skillui`):**
   - Run extraction CLI targeting a URL: `skillui --url https://notion.com/ --mode ultra` (00:06).
   - Change directory into the output folder and launch Claude Code: `cd notion-design && claude` (00:08).
   - Prompt Claude Code: `Build me a UI that matches this design system` (00:08).

2. **Skill #2 (`impeccable`):**
   - Install the tool from project root: `npx impeccable install` (00:15).
   - Reload agent (00:15).
   - Set content/initialize: `/impeccable init` (creates `PRODUCT.md` and `DESIGN.md`) (00:15).
   - Execute polishing command: `/impeccable polish the pricing page` (00:15).

3. **Skill #3 (UI UX Pro Max):**
   - Provide a prompt describing the app type, style, and call-to-action, e.g., `Build a landing page for a pet grooming service. Playful and friendly style, with booking CTA.` (00:23).
   - System reasons over the input, queries a design database, and generates tokens and code (colors, typography, component styling) (00:24 - 00:29).
   - Installation and setup command: not shown (00:21 - 00:30).

4. **Skill #4 (Playwright CLI):**
   - Claude opens a headless or automated browser session using Playwright CLI (00:32).
   - Tool captures a screenshot of the local running build (00:34).
   - Tool inspects output and catches runtime or console errors before returning final response (00:36).
   - Installation and setup command: not shown (00:31 - 00:38).

## 4. Inputs and settings

- `skillui` target URL flag: `--url https://notion.com/` (specific to presenter's example; 00:06).
- `skillui` mode flag: `--mode ultra` (fixed setting; 00:06).
- `skillui` output folder: `notion-design` containing `DESIGN.md` and `notion-design.skill` (00:08).
- Impeccable install command: `npx impeccable install` (fixed command; 00:15).
- Impeccable init command: `/impeccable init` (fixed command; 00:15).
- Impeccable target prompt: `/impeccable polish the pricing page` (specific to presenter's example; 00:15).
- UI UX Pro Max prompt: `Build a landing page for a pet grooming service. Playful and friendly style, with booking CTA.` (specific to presenter's example; 00:23).

## 5. Prerequisites the video assumes

- A working installation of Node.js and `npx` (00:06, 00:15).
- Claude Code installed and authenticated (`claude` CLI command available; 00:08).
- A local web development environment to host or render the frontend output (00:08, 00:36).
- Access to the skill packages (presenter instructs: `comment "Claude" down below, and I'll send them to you directly`, 00:40).

## 6. Failure points and gaps

- Install sources for `skillui` (e.g. npm registry name or GitHub repo) are not displayed; only the executed command `skillui --url ...` is shown (00:06).
- Exact package names and installation steps for UI UX Pro Max are not shown (00:21 - 00:30).
- Integration mechanism between Claude Code agent and Playwright CLI (MCP server, bash tool, or custom skill configuration) is not shown (00:31 - 00:38).
- The full configuration file setup (`brand-guidelines.pdf`, `SKILL.md`, `Resources`, zip archive shown at 00:03) is not demonstrated.
