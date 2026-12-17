# Sources and install commands

Both videos were watched on 2026-10-19 with the youtube-to-agent method (local frames + transcript, then Gemini as a second reader). The reconciled spec is in `../provenance/SPEC.md`.

| Tool | Named in | Install (verified on this machine) | Notes |
|---|---|---|---|
| SkillUI | Nick Automates Short R7CShvIxlGQ, 00:04–00:12 | `npm i -g skillui` (1.3.4); ultra mode needs `npx playwright install chromium` | Repo github.com/amaancoderx/npxskillui. Static mode is useless on JS-rendered sites. |
| Impeccable | Short 00:14; lustoykov r2P1v64pM28 1:38–4:01 | `npx impeccable install --global --providers=claude-code -y` (4.6.0) | `/impeccable init` writes PRODUCT.md; `document` writes DESIGN.md; `detect` is the deterministic scanner. |
| UI UX Pro Max | Short 00:21 | `npm i -g ui-ux-pro-max-cli` then `uipro init --ai claude --force` from `~` to refresh the global skill | v2.15 also installs `banner-design`, `brand`, `design`, `slides`, `ui-styling` skills alongside. |
| Playwright CLI | Short 00:31 | `npm i -g @playwright/cli` (0.1.22); the `playwright-cli` skill ships the command list | Commands used: `open`, `resize`, `screenshot`, `console`, `close`. |

Neither video shows an install command for Impeccable, UI UX Pro Max or Playwright CLI; the commands above come from the tools' own docs and were run here.
