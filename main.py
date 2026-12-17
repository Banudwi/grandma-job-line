#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line -- one-sentence entry.

The bounty asks for one sentence, at most 25 words and 200
characters, explaining a modern job so a grandmother both understands
it and laughs: plain words, an everyday comparison she already
knows, no industry jargon, and the job still recognisable once the
joke is told.

Drafts considered:

  A) The cloud angle: "I keep other people's photos in a warehouse
     in the sky." Rejected -- the cloud-as-warehouse line is the
     first idea anyone has for this prompt, and nobody in it reacts.

  B) The data angle: counting strangers' shopping lists so shops
     know what to sell. Rejected -- accurate but flat; the last
     clause explains the job instead of turning it.

  C) The content-moderator angle (CHOSEN): a job grandma has never
     heard of, explained through her own knitting group -- the
     speaker deletes strangers' worst 3 a.m. comments before the
     group ever sees them, and the cost is what no casserole fixes.

Draft gate check for the chosen line:
  - Counted detail: the worst comments arrive at 3 a.m. -- a specific
    hour every moderator recognises, not a vague "bad comments".
  - Named human and scene: Grandma herself, addressed directly, and
    her knitting group as the people being protected -- a
    kitchen-table image she already knows.
  - Voice: first person, speaking to Grandma, not a job description
    reported in third person.
  - Second/third idea: not the stock cloud or data lines, but a
    genuinely modern, invisible job made visible through her world.
  - Turn = human consequence in the last clause: "no casserole
    fixes what I've read" -- the cost lands on the speaker, in
    grandma's own currency of comfort food, nothing explained after.
  - Format: one sentence, 24 words, under the 25-word cap and the
    200-char gate, no jargon beyond the job's own name, which the
    rest of the sentence then explains.

The program is deliberately trivial and deterministic: it validates
the entry (one line, word cap, character cap) and writes it to
entry.txt in the harness output directory. No dependencies, no
network, no randomness -- identical bytes on every run.
"""

import os
import sys

ENTRY = (
    "Grandma, I'm a content moderator — I delete strangers' worst "
    "3 a.m. comments before your knitting group sees them; no "
    "casserole fixes what I've read."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry fits the bounty format.

    The word cap is checked on whitespace-split tokens, which counts
    the em dash as a token of its own -- stricter than the bounty's
    own count, so a pass here passes there too.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry is over the {MAX_WORDS}-word cap")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is over the {MAX_CHARS}-character cap")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY.split())} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
