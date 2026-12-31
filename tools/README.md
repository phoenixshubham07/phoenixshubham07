# Profile art

`build.py` writes every SVG in `assets/` except `stack.svg`. All text is drawn as outlines, because
GitHub shows README images as `<img>`, which can't load web fonts.

To change a number or a line of copy, edit the data near the bottom of `build.py`, then run from the
repo root:

```
uv run --python 3.12 --with fonttools --with uharfbuzz python tools/build.py
```

The script downloads its two fonts into `tools/.fonts/` (ignored by git) on the first run. It fails
loudly when a line of text no longer fits its box, so shorten the copy rather than the check.

`activity.py` draws the Activity chart from the GitHub contribution calendar, which counts private
work too. `.github/workflows/activity.yml` runs it every day and publishes `activity.svg` to the
`output` branch. To try it locally:

```
GITHUB_TOKEN=$(gh auth token) uv run --python 3.12 --with fonttools --with uharfbuzz python tools/activity.py --out dist
```

Dates worth marking on the trend line live in `MILESTONES` at the top of `activity.py`.

## Third-party material

- **Space Grotesk** (Florian Karsten) and **JetBrains Mono** (JetBrains): SIL Open Font License 1.1.
  Their glyph outlines appear in the generated SVGs.
- **`assets/stack.svg`** comes from [skill-icons](https://github.com/tandpfun/skill-icons),
  MIT License, Copyright (c) 2022 tandpfun.
- The Supermaya and Starza logos in `brand/` belong to Supermaya, and the Syntrox mark to Syntrox.
  They are used here to show where I work.
