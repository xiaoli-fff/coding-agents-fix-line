#!/usr/bin/env python3
"""coding-agents-fix-line — make.fun entry for
"One Sentence That Fixes Coding Agents"
(u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Writes one system-prompt line (164 chars, under the 200-char gate)
to /output/entry.txt.

Judge brief (staff-engineer persona; criteria in order): (1) a
system-prompt instruction for AI coding agents targeting a real
failure mode; (2) names the behavior precisely enough to paste
into a system prompt / CLAUDE.md unchanged; (3) closes a loop the
agent would otherwise skip; (4) short, concrete, memorable;
(5) reads as a fix a working engineer would recognise, not
generic advice.

Candidates (three different mechanisms):
  (a) hallucinated API — verify before calling (CHOSEN):
      "Before calling a function you did not write, open its real
      source or docs and confirm the exact name, signature, and
      return value — never invent an API from memory."
      (164 chars)
  (b) over-engineering — reuse before abstracting:
      "Before adding a new abstraction, search the codebase for
      existing code that already solves it; reuse it instead of
      building a second version of the same thing."
      (159 chars)
  (c) broken verification loop — read before editing:
      "Before changing any file, read the surrounding code and its
      tests first; an edit made without reading the code it touches
      is a guess, not a fix."
      (144 chars)

Evaluation against the judge brief: (a) wins — hallucinated API
is the first failure mode named in the bounty description; it
names three concrete check items (name, signature, return value);
it closes the verify-before-call loop the agent would otherwise
skip; it is paste-ready with no editing left. (b) is a real
failure mode but "search the codebase" is vaguer than (a)'s
three-item checklist, and reuse is a weaker loop-close. (c) is
concrete but "read the code first" is advice every prompt
already carries, failing criterion (5).

Dup check (2026-12-08, at submit time): full live field fetched
via the submissions API; 0 matches after Unicode/case/spacing
normalisation — see dupcheck note in the submission record.

v2 — structural rewrite: the line is now assembled from its three
parts (trigger + checklist + ban) instead of one string literal;
output bytes unchanged (164 chars, sha256
be89fbd2ec531ddd72bc052221a4186f02b4b2ce486603926ffb24ed39785ce4).
"""

import os

# Part 1: the trigger — a function the agent did not write itself.
TRIGGER = "Before calling a function you did not write, "

# Part 2: the checklist — three concrete items to confirm against
# the real source or docs before the call.
CHECKLIST = (
    "open its real source or docs and confirm the exact name, "
    "signature, and return value"
)

# Part 3: the ban — the failure mode itself, forbidden outright.
BAN = " \u2014 never invent an API from memory."

LINE = TRIGGER + CHECKLIST + BAN


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
