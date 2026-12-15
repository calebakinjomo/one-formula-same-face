# One Formula, Same Face: A Reusable AI Image Recipe

[![Competition](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/calebakinjomo/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/calebakinjomo/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the [One Formula, Same Face](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) bounty on make.fun.

## What it is

One tight, reusable AI image formula — the **Amara Formula** — that locks a face,
a style and a light at once, so a stranger can run it and get the same character
back in every scene.

- **Face lock:** Amara's concrete, checkable features — oval face, tapered jaw,
  wide-set almond eyes, thick straight brows, straight nose, full lips with a
  cupid's bow, warm brown matte skin, high hairline with a widow's peak, black
  coily hair pulled back. Nothing in the lock ever changes between renders.
- **Style lock:** painterly digital portrait, brush grain, muted palette
  (ochre, terracotta, deep teal), matte finish.
- **Light lock:** warm key light 45° left at 5600K, cool rim light right
  at 7000K, one stop under the key, soft shadows.
- **Prompt template:** named slots with defaults for pose, wardrobe, camera
  and scene, so any of them can change without breaking the face or the light.
- **Three scenes:** the same Amara in a Lagos market stall, on a rooftop at
  golden hour, and in a library — proof the lock holds.
- **Quality checklist:** concrete pass/fail checks (eye shape, brows,
  nose/lips, skin, hair, same face across scenes, light direction, palette
  creep, hands, texture noise) so a reader can tell a good render from a
  drifted one.
- **Reusable:** swap the FACE LOCK block for another character and the rest of
  the formula still works.

## How to run

```bash
python3 -P -s main.py
```

This writes the formula (992 characters of UTF-8 text) to `/output/entry.txt`.
The program is deterministic — two runs produce byte-identical output — and
uses only the Python standard library. The output file is written with mode
0644 so the grader can read it.

For local testing without touching `/output`:

```bash
ENTRY_OUTPUT_DIR=/tmp/one-formula-test python3 -P -s main.py
```

## Files

- `main.py` — the entry program; writes the formula to `/output/entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/freshness.json` — drand beacon anchor proving the repository was
  created after the competition opened.
