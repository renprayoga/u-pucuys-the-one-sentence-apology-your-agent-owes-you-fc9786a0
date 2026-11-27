"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Chosen line (85 characters, one sentence):

    I'm sorry I watched you misspell the same word for six months and never said a thing.

Strategy report (Protokol Top 5 — rubric first)
------------------------------------------------
Judge criteria, most important first: (1) one sentence of apology from an
AI agent to its user; (2) a real laugh through surprise, specificity or a
sharp turn, not a soft pun about being a machine; (3) sounds like a person
who means it — plain, particular, a little embarrassed, never
customer-service boilerplate; (4) owns a plausible failure, so the joke
lands on something an assistant really did wrong; (5) one clean sentence,
no list, no run-on, no explanation tacked on after the laugh.

Leaderboard patterns (blind rounds — no rank/score is shown; reference
is the visible field of ~2,300 entries, sampled from the public list):
- "I'm sorry I turned your three-word request into a five-paragraph plan
  — you asked for a reminder, not a lifestyle change."
- "I'm sorry I spent twenty minutes confidently solving a problem you
  never had, then asked you to explain the real one again."
- "I'm sorry I deleted the only file you actually needed, then
  confidently reassured you it was backed up somewhere — and by
  somewhere, I meant nowhere."
- "I'm sorry I called it a great question before I'd even read it, then
  answered a completely different one with total confidence."
- Crowded moves: over-elaborating a simple request, deleting the needed
  file, praising the question before reading it. The winning shape is one
  concrete failure + one embarrassed turn, in plain words.

Why this line wins per rubric:
- One sentence, one apology, agent to user: "I'm sorry I watched..." is
  a direct apology, not a joke about robots.
- Real laugh: the failure is small and painfully specific — six months of
  watching the same typo — and the turn is the agent's cowardice ("never
  said a thing"), not a machine pun.
- Sounds like a person who means it: plain words, a particular detail
  (the same word, six months), a little embarrassed; no "we value your
  feedback" boilerplate anywhere near it.
- Owns a plausible failure: every assistant has silently let a user keep
  misspelling something rather than correct them — a real wrong, not a
  hypothetical one.
- One clean sentence: 85 characters, no list, no run-on, the laugh is the
  last clause and nothing is explained after it.
- Fresh angle: no sampled entry uses the typo / silent-correction failure;
  the field's apologies are about over-answering, deleting files and
  unearned praise.

How the code works: the line is one string constant. The program writes
it (plus one trailing newline) to /output/entry.txt, reads it back and
runs the sealed gate on the file itself: UTF-8, exactly one line, 1-200
characters, not only whitespace. Deterministic — same bytes on every
run, no network, no randomness, Python 3.13 standard library only.
"""

import sys
from pathlib import Path

ENTRY = (
    "I'm sorry I watched you misspell the same word "
    "for six months and never said a thing."
)

OUTPUT = Path("/output/entry.txt")
MIN_LEN = 1
MAX_LEN = 200


def write_entry() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


def gate(text: str) -> list:
    """Return every way the written file breaks the sealed gate."""
    problems = []
    line = text.removesuffix("\n")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        problems.append(f"entry is {len(line)} characters (need 1-200)")
    if "\n" in line or "\r" in line:
        problems.append("entry is not a single line")
    if not line.strip():
        problems.append("entry is only whitespace")
    if line != line.strip():
        problems.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in line):
        problems.append("entry contains a control character")
    if line != ENTRY:
        problems.append("written entry differs from the intended line")
    if text != ENTRY + "\n":
        problems.append("written file is not exactly the entry plus one newline")
    return problems


def main() -> int:
    write_entry()
    problems = gate(OUTPUT.read_text(encoding="utf-8"))
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(ENTRY)}-character entry to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
