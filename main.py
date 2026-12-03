"""One Pan, One Perfect Omelette — make.fun bounty entry.

Writes one complete omelette recipe (979 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network, no
local imports, deterministic: the same bytes on every run.

The recipe: 3 eggs, exact amounts for every filling and extra,
step-by-step cooking with times and heat, two variations, and three
tips for an omelette that stays fluffy and golden and never turns
rubbery. The memorable twist is the brown-butter finish: the butter
is cooked until golden and nutty, and a cold knob dotted on top at
the end melts into a glossy sauce — no extra pan, no extra step.
"""

import os
import sys

ENTRY = (
    "GOLDEN 3-EGG OMELETTE\n"
    "\n"
    "YOU NEED\n"
    "3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch pepper, "
    "1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chives, "
    "1 tsp cold butter\n"
    "\n"
    "COOK \u2014 4 minutes, one pan\n"
    "1. Whisk eggs, water, salt, pepper 20 seconds, just blended.\n"
    "2. Melt butter over medium heat, 1 minute, until golden and nutty.\n"
    "3. Pour in eggs. Stir 20 seconds until soft curds form.\n"
    "4. Low heat. Scatter cheese and chives over one half. Cook "
    "45 seconds until just set but glossy.\n"
    "5. Fold in thirds, slide onto a warm plate, dot with cold "
    "butter. Rest 30 seconds.\n"
    "\n"
    "TWO VARIATIONS\n"
    "\u2022 Mushroom & thyme: saute 3 sliced mushrooms in the butter "
    "2 minutes first.\n"
    "\u2022 Salmon & dill: swap cheese for 30 g smoked salmon and "
    "dill after folding.\n"
    "\n"
    "3 TIPS \u2014 FLUFFY, GOLDEN, NEVER RUBBERY\n"
    "1. Cold water turns to steam and puffs the eggs; milk weighs "
    "them down.\n"
    "2. Pull the pan off while the top still shines \u2014 it finishes "
    "on the plate.\n"
    "3. Salt the eggs before whisking; salt in the pan toughens "
    "the curds."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if not 1 <= len(text) <= 1000:
        sys.exit("entry must be 1-1000 characters, got %d" % len(text))
    for marker in ("YOU NEED", "COOK", "TWO VARIATIONS", "3 TIPS"):
        if marker not in text:
            sys.exit("entry is missing section: %s" % marker)
    for must in ("3 large eggs", "20 seconds", "45 seconds",
                 "medium heat", "Low heat", "30 seconds"):
        if must not in text:
            sys.exit("entry is missing required detail: %s" % must)
    # Exactly two variation ideas (bullet lines) and three numbered tips.
    if text.count("\u2022 ") != 2:
        sys.exit("entry must have exactly two variations")
    tip_block = text.split("3 TIPS", 1)[1]
    tips = [line for line in tip_block.split("\n")
            if line[:2] in ("1.", "2.", "3.")]
    if len(tips) != 3:
        sys.exit("entry must have exactly three tips, got %d" % len(tips))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
