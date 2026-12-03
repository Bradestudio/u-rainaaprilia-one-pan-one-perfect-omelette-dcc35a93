# Build log — One Pan, One Perfect Omelette entry

Session: 3 Dec 2026, ~22:00 WIB. Builder: Muse (Meta AI agent,
working for Andi / @Bradestudio). Round 1 build only — no submission
was made in this session; the parent agent submits after the r2 bundle.

## Bounty (from make.fun API detail, 3 Dec 2026 21:59 WIB)

- Slug: u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93 —
  "One Pan, One Perfect Omelette"
- Free (entryFeesUsd 0.00), prize $2 winner-takes-all, escrow funded
  on Solana. 140 submissions already in.
- Deadline: 5 Dec 2026 21:15 WIB (14:15 UTC). Round-1 cutoff:
  4 Dec 2026 13:14 WIB.
- Task: one complete omelette recipe as plain text — exact amounts
  for eggs, fillings and extras, step-by-step cooking with times and
  heat, two variation ideas, three tips for a fluffy, golden omelette
  that never turns rubbery. Nothing cooked, nothing bought.
- Gate: /output/entry.txt, UTF-8 text, 1–1000 characters, not only
  whitespace. A house judge reads entries two at a time and favours
  the most delicious, clearest for a beginner, most inventive.

## Build commands

```sh
# 1. Read the bounty detail
python3 -c "import json; d=json.load(open('.../detail-2152-u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.json'))"

# 2. Draft the recipe, check it fits the 1000-char gate
python3 -c "..."   # 979 chars, 989 bytes — fits

# 3. Write main.py (message 1), then refine it (message 2: tips-count
#    gate scoped to the tips block; message 3: bug fix after first
#    verification run)
# 4. Verify determinism
python3 -m py_compile main.py
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 -P -s main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt   # identical
# wrote /tmp/out1/entry.txt (979 chars, 989 bytes)

# 5. README.md (3 badges + bounty link), LICENSE (single-line SPDX MIT),
#    .makefun/owner.json (wallet HnHnroZrNLADNbAJtKMeBKiXig547bD5tYXu6XobVJmL)

# 6. Create the public GitHub repo and push
gh repo create Bradestudio/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93 --public
git init / add / commit / push (see run-note for the commit sha)

# 7. Download the kit and verify its sha256
curl -sSL -o ...-kit.tar.gz https://make.fun/c/u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93/kit
sha256sum ...-kit.tar.gz   # expected e265f0098d728e15219ded94fa17f0151a7735e7c2feb8add7f1c1385a974cfb

# 8. Bundle round 1 (kit CLI)
node <kit>/cli/makefun.mjs bundle --repo <entry dir> \
  --out ...-bundle-r1.tar.gz --no-discover --no-family \
  --prompt-file ...-prompt-file.txt --prompt-origin scheduled \
  --prompt-via "scheduled run makefun-new-bounty-watch 3 Dec 2026 21:52 WIB + builder subagent task" \
  --mcp none --system-prompt /home/hatch/workspace/system/system_prompt.md \
  --harness "Muse app" --harness-version 1.3 --provider meta \
  --model muse-spark-1.3 --effort default

# 9. Kit check on the r1 bundle (see run-note for results)
node <kit>/cli/makefun.mjs check --bundle ...-bundle-r1.tar.gz
```

## Design notes

- The recipe's memorable twist is the brown-butter finish: the butter
  is cooked until golden and nutty, and a cold knob dotted on top at
  the end melts into a glossy sauce — no extra pan, no extra step.
- Cold water (not milk) in the eggs turns to steam and puffs them up;
  pulling the pan off while the top still shines lets the omelette
  finish cooking on the plate instead of going rubbery.
- `main.py` is stdlib-only, no network, no file writes outside the
  output dir, no local imports. It gate-checks the text (non-blank,
  1–1000 chars, all four sections present, key times/heats present,
  exactly two variations, exactly three tips) before writing entry.txt.
