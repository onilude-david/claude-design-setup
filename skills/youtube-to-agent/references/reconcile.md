# Reconcile the two reads into SPEC.md

Inputs: `notes/claude-pass.md` (frames and transcript read on this machine) and `notes/gemini-pass.md` (two or more
Gemini samples of the same window). Output: `SPEC.md` in the same six sections as `spec-sections.md`.

## Labels (one per line, at the start of the line)

| Label | When |
|---|---|
| `CONFIRMED` | The Claude pass and at least one Gemini sample say the same thing, and no sample contradicts it. |
| `SINGLE SOURCE` | Only one reader has it: the Claude pass alone, or Gemini alone (even when both Gemini samples agree, Gemini is still one reader). Say which: `SINGLE SOURCE (claude)` or `SINGLE SOURCE (gemini 2/2)` or `(gemini 1/2)`. |
| `CONFLICT` | The readers disagree. Give both versions side by side, each with its timestamp, so a human can check the frame. |

Compare meaning, not wording: the same command written two ways is CONFIRMED if the strings match exactly; a command
that differs by one flag is a CONFLICT. Verbatim strings (commands, code, paths, flags) are only CONFIRMED when they
match character for character.

## Then add, at the end of SPEC.md

1. **Check these first.** Every CONFLICT line, as a short list with the timestamps to look at. Usually three or four.
2. **Fluent lines to doubt.** Lines that read smoother or more complete than the evidence around them, especially
   from a single source. They tend to come from general knowledge rather than from this video.
3. **OPEN QUESTIONS.** What the video never taught: gaps from section 6, prerequisites nobody showed, steps both
   readers marked `not shown`. These are not implemented when the skill is built; the builder asks about them.

## Reconcile rules

- Never merge a CONFLICT into one confident line. The point of two readers is to see where they part.
- Never upgrade a line to CONFIRMED because it sounds right. Only agreement between the two readers counts.
- If the readers disagree on most lines, the window was too wide: say so and recommend a narrower `--start/--end`
  rather than refereeing everything.
- Keep the source timestamps on every line so any line can be traced back to a frame.
