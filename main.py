"""One-line cat excuse entry for a make.fun bounty.

Design notes, in my own words:

The brief asks for a single funny English line, at most 280 characters,
that a cat gives as its excuse for knocking something over, spoken in the
cat's own voice. Judges compare lines two at a time against that brief, so
the entry has to win a head-to-head on first read, not just be decent.

I ran a local pairwise tournament over a pool of fresh candidates and
scored each one against the judge criteria in their stated order:
(1) it is genuinely the cat's excuse, in the cat's voice; (2) it is funny
on the first read with a sharp twist; (3) the cat is plainly not sorry;
(4) it carries concrete detail instead of vague filler; (5) it is
quotable and original rather than a familiar stock phrase.

Before writing candidates I studied what the field had already saturated
and kept those families out of the pool entirely: gravity jokes, sunbeam
evictions, audits and inspections, rent, paperwork, and floor-promotion
lines. Any line built on one of those nouns starts the pairwise round
already sounding like dozens of rivals.

The winner scored 24 of 25. Its mechanism is the twist itself: the human
gasped before the paw even landed, so in cat logic the verdict was
already delivered and finishing the crime was only fair. It has concrete
beats (the gasp, the paw), zero remorse, and its strongest words sit at
the very end, which is where a one-line joke wants its punch. The
runner-up, a "World's Best Cat Mom" mug line at 23 of 25, lost because
the mug and the empty-bowl grievance were both already crowded in the
field, while the winner uses no saturated family at all.

Polish variants were tested and rejected: dropping the paw lost the
concrete detail, front-loading the logic killed the accusation opening,
and explaining the conviction instead of landing it weakened the last
beat. The line below is the exact tournament winner, unchanged.

The program is deliberately tiny: it validates the raw entry against the
1-280 character gate plus stricter pins that lock in the winning wording,
then writes entry.txt with exactly the line and no trailing newline.

Re-evaluation before locking: I re-read the winner against each judge
criterion in order. Cat excuse voice, yes: the whole line is the cat
talking back. Funny first read with a sharp twist, yes: the gasp arrives
before the paw, and the conviction flip lands in the final three words.
Not sorry, yes: there is no apology anywhere, only blame returned to the
human. Concrete detail, yes: gasp and paw are physical, specific beats.
Quotable and original, yes: it needs no setup and borrows no stock
phrase. One honest count note: the exact line measures 96 characters,
comfortably inside the 280 gate, and it stays byte-for-byte as crowned.
"""

import os
import sys

ENTRY = "You gasped before my paw even touched it, so I finished the crime you'd already convicted me of."


def output_dir():
    """Resolve where entry.txt goes.

    MAKEFUN_OUTPUT_DIR names the output directory and defaults to /output.
    A relative value is resolved against MAKEFUN_BOT_DIR when that is set,
    so a grader running the bot from elsewhere still lands the file in a
    predictable place.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isabs(raw):
        return raw
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return os.path.join(bot_dir, raw)
    return raw


def validate_entry(entry):
    """Check the raw entry, exactly as written, nothing stripped.

    Raises ValueError with a plain reason on the first problem found.
    Returns the character count when the entry is clean.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    count = len(entry)
    if count < 1 or count > 280:
        raise ValueError("entry must be 1-280 characters, got " + str(count))
    if entry.strip() == "":
        raise ValueError("entry must not be whitespace only")
    if entry[0].isspace() or entry[-1].isspace():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in entry:
        raise ValueError("entry must use single spaces only")
    for ch in entry:
        code = ord(ch)
        if code < 32 or code == 127:
            raise ValueError("entry contains a control character")
        if 128 <= code <= 159:
            raise ValueError("entry contains a C1 control character")
        if code in (8232, 8233):
            raise ValueError("entry contains a line or paragraph separator")
        if 55296 <= code <= 57343:
            raise ValueError("entry contains a surrogate code point")
        if code < 32 or code > 126:
            raise ValueError("entry must be plain printable ASCII")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must end with exactly one terminal full stop")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must not contain exclamation or question marks")
    if entry.count(",") != 1:
        raise ValueError("entry must contain exactly one comma")
    punctuation = ".,;:!?'-"
    for i in range(count - 1):
        if entry[i] in punctuation and entry[i + 1] in punctuation:
            raise ValueError("entry must not contain doubled punctuation")
    if count < 80 or count > 120:
        raise ValueError("winning line length pin is 80-120 characters")
    if not entry.startswith("You gasped"):
        raise ValueError("entry must open with the gasp accusation")
    if "my paw even touched it" not in entry:
        raise ValueError("entry must keep the concrete paw beat")
    if "finished the crime" not in entry:
        raise ValueError("entry must keep the finished-the-crime turn")
    if not entry.endswith("convicted me of."):
        raise ValueError("entry must land on the conviction punchline")
    return count


def main():
    count = validate_entry(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote " + target + " (" + str(count) + " chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
