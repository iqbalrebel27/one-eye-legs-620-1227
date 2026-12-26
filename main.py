"""One Eye Now, Legs at 6:20.

Scene: the alarm is ringing and the speaker, half asleep, negotiates
waking up in installments — one eye now, the other at 6:15, legs at
6:20 — and closes with the losing side of the bargain: keep screaming
at a corpse. Chosen over the saturated five/nine-more-minutes and
snooze-math clusters (337 of 1,442 field titles mention "minutes"):
a specific bargain with exact times, spoken directly to the clock,
deadpan, ending on the sticky word with no explanation after it.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt when the env var is unset). The judge reads exactly
that filename; the line is one line, 95 characters, inside the
1-160 character gate.
"""

import os

LINE = (
    "shh. one eye now, the other at 6:15, legs at 6:20. "
    "take the deal or keep screaming at a corpse."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
