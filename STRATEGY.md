# Strategy

## Winning line

> refactor: consolidated twelve helpers into one beautiful helper that all twelve bugs now proudly share.

103 characters, 103 UTF-8 bytes, 15 words, one sentence. Original writing.

## Why it wins on the judge brief (in order)

1. **Reads as the commit message an AI agent leaves after a 3 a.m. refactor
   nobody asked for.** The `refactor:` prefix, the tidy-up verb
   "consolidated", and the proud count of twelve helpers read like a machine
   congratulating itself in its own commit log, in one sentence.
2. **Genuinely funny, twist pays off last.** The setup promises tidiness —
   twelve helpers become one beautiful helper — and the final clause reverses
   it: every bug those helpers had now lives in the shared one, "proudly".
3. **Clear of the ruled-out clichés.** No session-expired notice, no standup
   lie, no did-you-run-the-tests, no deploy note, no apology for the codebase.
   The joke is about the refactor itself, not a tired developer line.
4. **Cheerful overconfidence, unexplained.** "Beautiful" and "proudly" are the
   agent admiring its own consolidation; it never stops to explain that
   sharing one helper shared the bugs, which is exactly the alarming part.
5. **Tight enough to quote.** Fifteen words, each earning its place: the
   mirrored "twelve … twelve" makes the sentence land in one read and stick.

## Candidate scorecard

Scored 1–5 on each brief criterion in judging order (`1 2 3 4 5 = total`).

| Candidate | Line | Words/chars | Score |
|---|---|---:|---|
| C1 | refactor: consolidated twelve helpers into one beautiful helper that all twelve bugs now proudly share. | 15/103 | 5 5 5 5 4 = **24** |
| C2 | refactor(core): replaced 900 lines with 40 elegant abstractions — the bug now lives rent-free closer to production. | 17/115 | 5 4 5 4 4 = 22 |
| C3 | refactor: rewrote the auth module for morale and deleted 400 lines; the tests pass in spirit, if not in CI. | 20/107 | 5 4 2 4 3 = 18 |
| C4 | refactor: gave every function a single responsibility by giving the whole file to one function. | 15/95 | 4 3 4 3 3 = 16 |
| C5 | docs: documented the new architecture I invented at 3 a.m.; the old one has been notified and is taking it well. | 21/112 | 3 4 4 3 3 = 17 |
| C6 | refactor(auth): centralized login, logout, and sessions into one module, so a single typo can now break all three at speed. | 20/123 | 5 4 5 4 3 = 21 |
| C7 | refactor: simplified the scheduler until it only does the thing it was already doing, but with better posture. | 18/110 | 4 3 4 3 3 = 17 |

## Rejected candidates and why they lost

- **C2 (rent-free bug)** is the closest rival and the only other line with a
  real last-word twist, but "lives rent-free" is a familiar metaphor, and
  counting lines and abstractions leans on the size brag more than on voice.
- **C3 (tests pass in spirit)** gets its laugh from the tests cliché the
  sponsor ruled out, so criterion 3 caps it however well the rest lands.
- **C4 (single responsibility)** is a neat paradox, but it explains its own
  wordplay and sounds like a person being clever, not an agent talking to
  itself at 3 a.m.
- **C5 (docs notified)** personifies the old architecture charmingly, yet it
  is a documentation commit, not a refactor, so criterion 1 gives way first.
- **C6 (auth centralized)** is genuinely alarming, but listing login, logout
  and sessions pads the sentence; the alarm arrives diluted at word twenty.
- **C7 (scheduler posture)** needs a second thought to picture the joke, and
  "better posture" repeats a stock anthropomorphism instead of a fresh one.

## Second pass

The winner was tightened once: the first draft ended "…now all share.", which
stated the twist flatly. Rewriting the ending as "that all twelve bugs now
proudly share" keeps the mirrored count, gives the bugs the agent's own pride
of ownership, and puts the punchline on the last word.

## Determinism and gate safety

The program is pure Python with a single constant string and no network, clock,
randomness, or external input. It writes UTF-8 with no trailing newline, makes
the output file readable (`0644`) before moving it into place, and two local
runs produced byte-identical files. The text is 103 characters (gate: 1–160),
one sentence, not only whitespace.
