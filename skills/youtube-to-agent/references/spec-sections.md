# The six-section build spec

Both readers (the Claude pass and every Gemini sample) write to exactly these six sections, in this order, so the
reconcile step can compare them line by line. `scripts/gemini_review.py` reads this file and sends it to Gemini, so
edit it here and both readers change together.

## Rules for every line

- Put a timestamp on every claim about a moment in the video (`MM:SS`, or `H:MM:SS` past an hour). Timestamps are
  pointers for a human to check, not measurements.
- Quote on-screen text, commands, code, file names, flags, URLs and error messages verbatim. If a frame is too small
  or blurred to read, write `unclear` and give the timestamp. Never retype it from memory.
- Write `not shown` when the video does not show or say something. Do not fill a gap from general knowledge of how
  this kind of tutorial usually goes. The step that makes this video different is the one worth keeping.
- Keep names (tools, services, settings, phrases the presenter uses). Treat numbers you did not read off the screen
  as approximate.
- One claim per line, so each line can be labelled on its own later.

## 1. Outcome

What exists when the tutorial is finished, in two or three lines: the thing built, what it does, how it is triggered.

## 2. Tools, services and versions

Every tool, library, model, service, account and plan used, each with its version or tier exactly as shown, and the
timestamp it first appears. Mark anything paid.

## 3. Steps, in order

A numbered list. Each step: timestamp, what the presenter does, and every command, code block, prompt or setting
typed in that step, verbatim. Include steps done off-camera if the presenter says they were done.

## 4. Inputs and settings

Every value the presenter typed or chose (names, paths, environment variables, flags, prompts, options), and for
each one whether it is specific to the presenter's setup (an account, a key, a folder) or fixed by the method.

## 5. Prerequisites the video assumes

Everything the video takes as already done or already known: installs, accounts, keys, permissions, earlier videos,
"you'll want to have X set up" asides. Quote the aside and its timestamp. This section is often where a rebuild fails.

## 6. Failure points and gaps

Errors or warnings shown and how they were fixed; workarounds; anything cut, skipped, sped through or left
unexplained; places where the result on screen does not match what was said. End with the things a viewer would have
to work out alone.
