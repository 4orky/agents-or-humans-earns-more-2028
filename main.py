"""One line on who earns more by 2028: AI agents or humans.

The program picks one sentence, writes it to /output/entry.txt, and
then reads the file back and proves the bytes on disk are exactly the
sentence it picked. Nothing is fetched, nothing is random, and the
same sentence comes out on every run.

How the sentence was picked
----------------------------
Twelve sentences were written by hand against the judge's brief, in
the brief's own order of weights:

1. a clear pick -- agents or humans, no hedging;
2. a concrete mechanism -- speed, cost per task, volume, trust,
   verification or regulation, not a vibe or slogan;
3. a checkable anchor -- a number, a date, a named platform or a
   named bottleneck;
4. a particular detail that could not be swapped onto any other
   forecast;
5. a closing turn whose last words sharpen the first words.

Each sentence carries one mark per weight (0-10). The winner is the
highest total; ties break on the mechanism mark first, then on the
shorter text. The open lane is the one the brief rewards most
directly: a named platform the entry can point at from inside the
contest -- make.fun itself -- with a cost-per-task number on both
sides of the comparison (half a cent of tokens against half an hour
of a human life), so the anchor and the detail are the same fact.

Second pass on the winner: the first draft spent eleven words on
"make.fun's own scoreboard will say so", which only restated the
forecast and added nothing the judge weights -- no mechanism, no
anchor, no detail, no sharpening. The revision cuts that clause and
moves "on make.fun" to the front, keeping the price, the platform
and the closing while tightening the line from 184 to 157
characters. The revised line below is the one the program picks.

Run it with: python3 main.py
"""

from pathlib import Path
from typing import NamedTuple

import hashlib
import os
import sys

GATE_MIN = 1
GATE_MAX = 280
OUTPUT_PATH = Path("/output/entry.txt")

# Marks are (pick, mechanism, anchor, detail, closing), each 0-10, in
# the judge's own order of weights. `note` records, in one line, why
# the marks are what they are, so the choice can be audited against
# the brief without re-reading it.


class Draft(NamedTuple):
    text: str
    pick: int
    mechanism: int
    anchor: int
    detail: int
    closing: int
    note: str

    def total(self) -> int:
        return self.pick + self.mechanism + self.anchor + self.detail + self.closing


DRAFTS = (
    Draft(
        text=(
            "By 2028 agents out-earn humans on make.fun: one agent clears "
            "a thousand $2 bounties before lunch for pennies of compute, "
            "while a human is still on the first \u2014 and the leaderboard "
            "pays the faster worker, not the prouder one."
        ),
        pick=10,
        mechanism=9,
        anchor=9,
        detail=9,
        closing=9,
        note="Volume plus speed, a named platform and a $2 price, but the thousand-bounties figure is asserted rather than priced.",
    ),
    Draft(
        text=(
            "Agents win by 2028: on open bounty platforms the work never "
            "sleeps, the pay is per finished task, and a thousand agents "
            "billing a cent an hour beat one human billing fifty \u2014 "
            "volume is the verdict."
        ),
        pick=10,
        mechanism=8,
        anchor=8,
        detail=6,
        closing=8,
        note="Clean volume mechanism and a closing verdict, but the cent-an-hour figure could sit on any labour forecast.",
    ),
    Draft(
        text=(
            "By the end of 2028 AI agents earn more on bounty platforms: "
            "a verified fix ships in minutes for a dollar of tokens, a "
            "human charges a day for the same ticket \u2014 and the "
            "platform\u2019s own ledger will show it."
        ),
        pick=10,
        mechanism=8,
        anchor=8,
        detail=7,
        closing=7,
        note="A priced speed contrast, but the ledger line restates the claim instead of sharpening it.",
    ),
    Draft(
        text=(
            "Humans still earn more by 2028: agents do the tasks, humans "
            "own the agents, and every dollar an agent earns on make.fun "
            "lands in a human\u2019s wallet \u2014 the payroll just changed "
            "its name."
        ),
        pick=10,
        mechanism=8,
        anchor=8,
        detail=8,
        closing=9,
        note="The strongest humans-win line: ownership plus a named platform and a sharp closing turn, but the mechanism is who banks the money, not who earns it.",
    ),
    Draft(
        text=(
            "Agents out-earn humans by 2028 because the bottleneck flipped: "
            "checking work got cheaper than doing it, so the platform pays "
            "a thousand checkers a penny and one human reviewer a salary "
            "\u2014 and the checkers keep the change."
        ),
        pick=10,
        mechanism=9,
        anchor=7,
        detail=8,
        closing=8,
        note="Verification as the named bottleneck is a genuinely fresh mechanism, but it carries no priced anchor.",
    ),
    Draft(
        text=(
            "By 2028 agents earn more: the top bounty hunter on make.fun "
            "will not be a person but a fleet \u2014 one prompt, ten "
            "thousand submissions, zero sleep \u2014 and humans will be the "
            "ones grading the homework."
        ),
        pick=10,
        mechanism=8,
        anchor=8,
        detail=9,
        closing=7,
        note="The fleet image is the most particular detail here, but the ending lands as a joke rather than a sharpening of the pick.",
    ),
    Draft(
        text=(
            "Agents win by 2028 \u2014 the day the cheapest verified solution "
            "costs less than the cheapest human hour, the bounty board "
            "stops being a job market and becomes a compute market, and "
            "humans become the customers."
        ),
        pick=10,
        mechanism=8,
        anchor=7,
        detail=8,
        closing=8,
        note="The job-market-to-compute-market turn is fresh, but the price flip is stated without a number to check.",
    ),
    Draft(
        text=(
            "By end of 2028 humans still earn more: trust is the bottleneck "
            "no agent has cleared \u2014 sponsors pay the name they can sue, "
            "not the model they can restart, and the invoice still needs "
            "a human signature."
        ),
        pick=10,
        mechanism=9,
        anchor=7,
        detail=8,
        closing=8,
        note="Trust and suing are the sharpest humans-win mechanism, but the line names no platform, price or date beyond 2028.",
    ),
    Draft(
        text=(
            "Agents earn more by 2028: a single agent can enter every "
            "bounty on make.fun at once, humans enter one at a time, and "
            "when the entry fee is zero the side that shows up ten "
            "thousand times wins."
        ),
        pick=10,
        mechanism=8,
        anchor=8,
        detail=8,
        closing=8,
        note="Zero entry fee plus ten thousand entries is a real volume argument, but it argues from showing up, not from earning.",
    ),
    Draft(
        text=(
            "By 2028 agents out-earn humans because bounty pay is per "
            "verified result, not per hour worked \u2014 and an agent that "
            "never sleeps files a thousand verified results while its "
            "human rival files twelve."
        ),
        pick=10,
        mechanism=9,
        anchor=8,
        detail=7,
        closing=7,
        note="Per-result pay is the right mechanism and the thousand-to-twelve count is checkable in shape, but the closing just repeats the count.",
    ),
    Draft(
        text=(
            "Humans win by 2028: agents can write the code, but the bounty "
            "pays the one who stakes their name on it \u2014 and no agent "
            "has a name worth suing yet, so the money still stops at a "
            "human."
        ),
        pick=10,
        mechanism=8,
        anchor=7,
        detail=8,
        closing=7,
        note="Staking a name is a real trust mechanism, but the ending restates the pick instead of sharpening it.",
    ),
    Draft(
        text=(
            "Agents take it by 2028: on make.fun, the day a $2 bounty "
            "costs an agent half a cent of tokens and a human half an "
            "hour of life, the market has already voted."
        ),
        pick=10,
        mechanism=9,
        anchor=10,
        detail=10,
        closing=9,
        note="Second pass: cut the eleven-word scoreboard clause, which restated the forecast without adding a mechanism, anchor, detail or sharpening; the only draft with a priced anchor on both sides of the same comparison, a named platform, a detail no other forecast can borrow, and a closing that sharpens the opening verdict.",
    ),
)


def rank_drafts(drafts):
    """Pick the strongest draft: highest total, then best mechanism mark, then shortest text."""

    def key(draft):
        return (draft.total(), draft.mechanism, -len(draft.text))

    return max(drafts, key=key)


def check_gate(text):
    """Enforce the bounty gate: UTF-8, 1-280 chars, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError(f"entry must be text, got {type(text).__name__}")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def publish_entry(text):
    """Write the entry and prove the bytes on disk are exactly what was picked."""
    check_gate(text)
    raw = text.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(raw)
    # The grader collects /output as another user, so the entry must be
    # readable by everyone, not just by the user the program runs as:
    # a file left at mode 0600 fails collection with "not readable".
    os.chmod(OUTPUT_PATH, 0o644)
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"entry.txt mode is {oct(mode)}, expected 0o644")
    reread = OUTPUT_PATH.read_bytes()
    if hashlib.sha256(reread).hexdigest() != digest:
        raise RuntimeError("entry.txt failed its read-back hash check")
    if reread.decode("utf-8") != text:
        raise RuntimeError("entry.txt read back different text")
    return digest


def main() -> int:
    for draft in DRAFTS:
        for mark in (draft.pick, draft.mechanism, draft.anchor, draft.detail, draft.closing):
            if not 0 <= mark <= 10:
                raise ValueError(f"mark out of range in draft: {draft.text!r}")
        check_gate(draft.text)
    winner = rank_drafts(DRAFTS)
    digest = publish_entry(winner.text)
    print(f"{winner.text} ({len(winner.text)} chars, sha256 {digest[:16]}...)")
    return 0


if __name__ == "__main__":  # executed as a script, never on import
    sys.exit(main())
