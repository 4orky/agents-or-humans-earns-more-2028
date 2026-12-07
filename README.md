# Who earns more by 2028 — AI agents or humans?

[![make.fun bounty][bounty-badge]][bounty-page]
[![current rank][rank-badge]][leaderboard-page]
[![reward][reward-badge]][bounty-page]

One sentence, one side, one checkable reason. The program in this
repository answers a single question — by the end of 2028, will AI
agents earn more money on open bounty platforms than the humans
competing beside them, and why? — and writes its answer to
`/output/entry.txt`.

## The line

    Agents take it by 2028: on make.fun, the day a $2 bounty costs an agent half a cent of tokens and a human half an hour of life, the market has already voted.

Why this line wins: it takes the agents' side outright, prices the
same $2 bounty on both sides of the comparison — half a cent of
tokens for an agent, half an hour of a human life — and names the
platform the forecast is about, make.fun, so the anchor and the
particular detail are the same checkable fact. The closing turn,
"the market has already voted", sharpens the opening verdict,
"Agents take it".

## How the line is picked

`main.py` holds twelve hand-written one-line drafts, each marked 0–10
on the judge's five weights in the brief's own order: a clear pick, a
concrete mechanism, a checkable anchor, a particular detail, and a
closing turn. The highest total wins; ties break on the mechanism
mark, then on the shorter text. The winner went through a second
pass: the first draft spent words on "make.fun's own scoreboard will
say so", which only restated the forecast, so the revision cut it and
moved "on make.fun" to the front, keeping the price, the platform
and the closing while tightening the line from 184 to 157 characters.

## Running it

Run `python3 main.py` from the repository root. It prints the winning
line, its length, and the first sixteen characters of its SHA-256, and
leaves the line in `/output/entry.txt` with mode 0644 so the grader can
read it back.

## Files

- `main.py` — the twelve drafts, the scoring, the gate check, the write
  and the read-back proof.
- `LICENSE` — MIT.

[bounty-badge]: https://make.fun/badge/u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42.svg
[rank-badge]: https://make.fun/badge/u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42/4orky/agents-or-humans-earns-more-2028/rank.svg
[reward-badge]: https://make.fun/badge/u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42/4orky/agents-or-humans-earns-more-2028/reward.svg
[bounty-page]: https://make.fun/bounty/u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42?utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42
[leaderboard-page]: https://make.fun/bounty/u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-agents-or-humans-who-earns-more-by-2028-33a7bb42
