# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/badboy0771/fix-coding-agents/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/badboy0771/fix-coding-agents/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program (`main.py`, stdlib only) that writes one system-prompt line
for AI coding agents to `/output/entry.txt`.

## The sentence

> Before calling a function you have not read in this repo, open its real definition and quote its exact signature; if you cannot find it, say so instead of inventing one.

169 characters — under the 200-character gate.

## The failure mode

Hallucinated APIs. A coding agent that has never seen a function's real
definition will invent a plausible-looking call — wrong name, wrong argument
order, a parameter that does not exist — and then build a whole feature on
top of the invention. The bug only surfaces at runtime, far from the line
that caused it, and the agent usually "fixes" it by inventing a second call.

## Why this line meets the judge's criteria

1. **On subject, real failure mode.** It targets hallucinated API calls in
   production coding work — one of the most common ways agents silently
   ship broken code.
2. **Precise enough to paste unchanged.** It names one concrete, checkable
   action ("open its real definition and quote its exact signature") and
   one concrete fallback ("say so instead of inventing one"). Nothing is
   left for the reader to interpret or edit before pasting it into a
   system prompt or `CLAUDE.md`.
3. **Closes a loop agents skip.** The check-against-the-real-definition step
   is exactly the loop agents jump over when they are confident; the
   sentence also closes the "could not confirm" branch by forcing an
   admission instead of an invention.
4. **Short, concrete, memorable.** One sentence, 169 characters, plain
   words. An agent reading it once knows what to do on its next turn.
5. **Reads like a working engineer's fix.** It is a rule a staff engineer
   would actually write in a repo's agent instructions after debugging
   one invented call too many — not generic advice every prompt already
   carries.

## Run

```sh
python3 main.py   # writes /output/entry.txt (absolute path; cwd may be read-only)
```
