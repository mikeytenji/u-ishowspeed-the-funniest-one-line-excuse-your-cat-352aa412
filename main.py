"""One-line cat excuse entry for a make.fun bounty.

Design notes, in my own words:

The brief asks for a single funny English line, at most 280 characters,
that a cat gives as its excuse for knocking something over, spoken in the
cat's own voice. Judges compare lines two at a time against that brief, so
the entry has to win a head-to-head on first read, not just be decent.

The judge criteria, in their stated order, are: (1) it is genuinely the
cat's excuse, in the cat's voice; (2) it is funny on the first read with
a sharp twist; (3) the cat is plainly not sorry; (4) it carries concrete
detail instead of vague filler; (5) it is quotable and original rather
than a familiar stock phrase.

This line is a replacement. The previous live entry, the gasp-and-
conviction line ("You gasped before my paw even touched it..."), held a
house top-1000 place after the first blind round but fell to rank 3645
of 6426 in blind round 2, well outside that top-1000. A fresh three-
judge pairwise panel then compared the live line against the strongest
held candidate, and all three judges picked the candidate, each by a
decisive margin: 3 of 3, all telak. That unanimous, decisive verdict is
why the live entry is being swapped rather than defended.

The snow globe line wins criterion by criterion. Cat voice: it is the
cat calmly reporting an experiment it ran, in first person, with no
human narrator. Funny first read with a sharp twist: it twists twice,
first when the motive turns out to be checking whether the tiny people
inside the globe would scream, and again when their silence is judged
rather than regretted. Not sorry: there is no apology anywhere; the
closing verdict, "Cowards.", blames the victims for failing to perform.
Concrete detail: a snow globe and its tiny people are specific, physical,
and instantly pictured, not a vague "it" on a vague shelf. Quotable and
original: the last word carries the whole joke, needs no setup, and
borrows no stock phrase. It also uses none of the families the field had
already saturated: no gravity, no sunbeam eviction, no audit or
inspection, no rent, no paperwork, no floor promotion.

The runner-up was the slow-push line: "I pushed it slowly so you'd have
time to catch it. You chose to film." It is clean and the filming jab
lands, but it lost because its object stays an unnamed "it", so it gives
up the concrete-detail criterion, and its single twist is gentler than
the snow globe's double twist plus final one-word verdict. Against the
same criteria, the snow globe is funnier, more specific, and more
quotable, so the runner-up stays on the bench.

The three-sentence rhythm is doing real work in a pairwise comparison.
A single-sentence excuse has to land its whole twist in one breath, so
the judge either gets it instantly or moves on; this line instead runs
setup, experiment, verdict. The first sentence names the object and the
motive, the second reports the result in two flat words, and the third
is a one-word judgement that reframes the silence as a failure by the
tiny people rather than a mishap by the cat. Each full stop is a small
pause that makes the next beat land harder, and the shrinking sentence
lengths (long, short, one word) give the line a quotable cadence that a
single clause of the same length cannot match head-to-head.

The program is deliberately tiny: it validates the raw entry against the
1-280 character gate plus stricter pins that lock in the winning wording,
then writes entry.txt with exactly the line and no trailing newline. The
exact line measures 92 characters, comfortably inside the 280 gate, and
it stays byte-for-byte as crowned by the panel.
"""

import os
import sys

ENTRY = "It was a snow globe: I just wanted to see if the tiny people screamed. They didn't. Cowards."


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
    if chr(9) in entry:
        raise ValueError("entry must not contain tab characters; use single spaces")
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
    if entry.count(".") != 3 or not entry.endswith("Cowards."):
        raise ValueError("entry must have exactly three full stops and end on Cowards.")
    beats = entry.split(". ")
    if len(beats) != 3:
        raise ValueError("entry must keep its three beats: setup, experiment, verdict")
    if len(beats[1].split(" ")) != 2:
        raise ValueError("the middle beat must stay a flat two-word result")
    if beats[2] != "Cowards.":
        raise ValueError("the final beat must be the one-word verdict Cowards.")
    if entry.count(":") != 1:
        raise ValueError("entry must contain exactly one colon")
    if "!" in entry or "?" in entry:
        raise ValueError("entry must not contain exclamation or question marks")
    if "," in entry:
        raise ValueError("entry must not contain commas")
    punctuation = ".,;:!?'-"
    for i in range(count - 1):
        if entry[i] in punctuation and entry[i + 1] in punctuation:
            raise ValueError("entry must not contain doubled punctuation")
    if count < 80 or count > 110:
        raise ValueError("winning line length pin is 80-110 characters")
    if not entry.startswith("It was a snow globe:"):
        raise ValueError("entry must open by naming the snow globe")
    if "tiny people screamed" not in entry:
        raise ValueError("entry must keep the tiny-people experiment")
    if not entry.endswith("They didn't. Cowards."):
        raise ValueError("entry must land on the silent-cowards verdict")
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
