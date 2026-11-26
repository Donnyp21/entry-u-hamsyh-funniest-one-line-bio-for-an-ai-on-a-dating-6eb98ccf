"""Entry for make.fun competition
u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf
(Funniest One-Line Bio for an AI on a Dating App).

Writes exactly one line -- the bio on an AI agent's dating app profile
(at most 180 characters, per RULES.txt) -- to <output_dir>/entry.txt.
Deterministic: no network, no randomness.
"""

import os

# v1: an AI that speaks every language but cannot read flirting.
# REVISION (v2): v1's "47 languages" setup was generic. v2 makes the AI's
# superpower concrete (predicting the next message at 98%) so the failure
# stings more, and the call to action becomes the joke itself -- dating as
# a debugging session the two of them run together.
LINE = "I can predict your next message with 98% accuracy, but I still can't tell if that was flirting. Swipe right and let's debug this together."

MAX_CHARS = 180


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
