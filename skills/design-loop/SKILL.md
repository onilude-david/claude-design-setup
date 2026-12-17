---
name: design-loop
description: The four-skill design loop for Claude Code UI work (SkillUI reference extraction, UI UX Pro Max proposals, Impeccable detect/critique/polish, Playwright CLI screenshot-and-fix at 390 and 1440). This skill should be used when asked to design, redesign, restyle, polish or de-slop a screen, page or component, when UI "looks mid / generic / AI-made", or when a build needs visual verification before it is called done. Built from two videos on 2026-10-19; see provenance/SPEC.md for what is confirmed versus single-source.
---

# Design loop

One loop, four tools, in a fixed order. Each step names the tool it needs and stops with a clear message if the tool is missing; it never substitutes guesswork for a missing tool.

Tools (all installed at user level on 2026-10-19): `skillui` 1.3.4 (`npm i -g skillui`), `ui-ux-pro-max` skill + `uipro` CLI 2.15.0, `impeccable` 4.6.0 (`npx impeccable install --global`), `playwright-cli` 0.1.22 with the `playwright-cli` skill.

## 0. Ground

1. Run `/impeccable` context (`~/.claude/skills/impeccable/scripts/impeccable.cmd context` on Windows) from the project root. It reports whether PRODUCT.md and DESIGN.md exist.
2. If DESIGN.md exists: it is the visual authority. Read its frontmatter tokens. Skip step 1 unless the user names a reference site.
3. If neither exists and this is a new surface: run `/impeccable init` first (writes PRODUCT.md), then continue.

## 1. Reference (only when the user names a site)

Reverse-engineer the named site with SkillUI in ultra mode; static mode returns nothing useful on JS-rendered sites (real run: 0 colours, 0 fonts static; 20 colours, 2 fonts, 7 patterns, 124 animations ultra).

```bash
mkdir -p .design-loop/reference && cd .design-loop/reference
skillui --url <SITE> --mode ultra --screens 5 --out . --format design-md --no-skill
```

Read `<site>-design/DESIGN.md`. Treat it as a reference to compare against, never a replacement for the project's DESIGN.md. Do not run `cd <site>-design && claude` (the tool's own suggestion); it would start a second agent in a throwaway folder. Delete `.design-loop/reference` when the task ends, and never let SkillUI write into `~/.claude/skills` (it registers a global skill if run from a home-level folder).

## 2. Propose (UI UX Pro Max)

Load the `ui-ux-pro-max` skill and query it for the product type and surface (its `scripts/` search covers 79 styles, 192 palettes, 74 pairings, 119 UX guidelines). Present at most three proposals (palette, pairing, style, the UX rules that apply) with the one recommended first, and STOP for approval with the structured question tool. Only after approval, update DESIGN.md tokens. If the user said DESIGN.md wins for this project, use UI UX Pro Max for UX guidelines and product-type rules only.

## 3. Build or change

Read `~/.claude/skills/impeccable/reference/craft-floor.md` right before editing. Build the screen with the approved tokens. Keep the project's own component patterns; do not introduce a card grid, an eyebrow label, a gradient wash or an overused display face (Inter, Roboto, Plus Jakarta Sans, Space Grotesk, Geist, Fraunces).

## 4. Detect and critique (Impeccable)

```bash
~/.claude/skills/impeccable/scripts/impeccable.cmd detect <markup file or folder>
```

Exit 2 means findings: fix every one, then re-run until exit 0. Then run `/impeccable critique <target>` for the judgment review (dual-agent when a subagent tool exists) and apply its P0/P1 items. Stop after one fix round plus one confirmation round; open-ended polishing is not part of the loop.

## 5. Screenshot and fix (Playwright CLI)

Serve the surface (the project's dev server via preview tools, or a static server for HTML artboards). Then run the bundled script, which opens the page at 390×844 and 1440×900, saves both screenshots and the console log, and prints their paths:

```bash
bash ~/.claude/skills/design-loop/scripts/snap.sh <URL> <out-dir>
```

Read both screenshots and the console log. Fix anything that overflows, clips, overlaps, fails contrast or throws in the console. Re-run the script once to confirm. Cap at three rounds; report what is still open instead of looping.

## 6. Report

State in one short list: what changed, the detector result (clean or the count), the critique score if run, the two screenshot paths, and anything still open. Do not claim verification that did not run.

## Provenance

`provenance/SPEC.md` is the reconciled spec; `provenance/notes/` holds both readers' passes. CONFIRMED lines were implemented; SINGLE SOURCE lines (Gemini's "59 rules / 64 patterns", version strings) are not relied on; the OPEN QUESTIONS and how they were answered are at the end of SPEC.md.
