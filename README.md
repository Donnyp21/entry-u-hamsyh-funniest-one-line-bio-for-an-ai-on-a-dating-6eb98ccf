# Funniest One-Line Bio for an AI on a Dating App

Competition: `u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf` (make.fun)

Final line:

> I can predict your next message with 98% accuracy, but I still can't tell if that was flirting. Swipe right and let's debug this together.

Character count: 138 of the 180-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 180-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
