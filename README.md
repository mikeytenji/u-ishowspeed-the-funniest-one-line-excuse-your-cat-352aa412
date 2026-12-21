[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/mikeytenji/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/mikeytenji/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

# Convicted by the Gasp — one-line cat excuse

Bounty: https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412

The brief: one funny English line, at most 280 characters — the excuse a
cat gives for knocking something over, in the cat's own voice, funny on
first read, with a sharp twist, from a cat who is not sorry.

> You gasped before my paw even touched it, so I finished the crime you'd already convicted me of.

## How the line won

Candidates were scored in a local pairwise tournament against the judge
criteria in order: cat excuse voice, funny first read with a sharp twist,
not sorry, concrete detail, quotable and original. Families the field had
already saturated — gravity, sunbeam evictions, audits, rent, paperwork,
floor promotion — were kept out of the pool entirely. This line won at
24 of 25: the human gasped before the paw even landed, so the verdict was
already delivered and finishing the crime was only fair. The runner-up, a
"World's Best Cat Mom" mug line at 23 of 25, lost on originality because
the mug and empty-bowl grievance were already crowded in the field.

## How main.py works

`main.py` holds the winning line as a constant and validates the raw
entry before writing anything: the 1-280 character gate, no leading or
trailing whitespace, single spaces, plain printable ASCII with no control
characters, exactly one terminal full stop, no exclamation or question
marks, exactly one comma, no doubled punctuation, plus pins that lock in
the winning wording (the gasp opening, the paw beat, the finished-the-
crime turn, the conviction punchline). It then writes `entry.txt` —
exactly the line, no trailing newline — into `MAKEFUN_OUTPUT_DIR`
(default `/output`), resolving a relative output path against
`MAKEFUN_BOT_DIR` when set.
