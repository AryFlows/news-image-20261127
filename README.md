[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/AryFlows/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/AryFlows/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# Frost Front Page — 27 November 2026

A newspaper front page summing up Friday 27 November 2026's world news in
one 1024×1024 image, drawn entirely in code with PIL.

**Lead story:** an Iranian drone strike in Kuwait that killed two Italian
workers, which Tehran denies. Around it, twelve more stories — Gaza, the
Thanksgiving storm in the US, New Zealand's final election count, UK net
migration, the Depardieu trial, a tanker capsized off Ibiza, Ebola in Congo,
the Gukesh–Sindarov chess title match, Belgium's satellite factory, the
Karachi building collapse, Musk's SpaceX shares pledge, and India's Supreme
Court PMLA ruling — plus a ten-item "Also today — in brief" list. Every
story was first reported on 27 November 2026.

## How it runs

`build_image.py` draws `entry.png` (1024×1024, under 1 MiB). `main.ts`
(Node 22, stdlib only) copies it to `$MAKEFUN_OUTPUT_DIR` (default
`/output`). No network, no downloaded assets — every pictogram is drawn
from shapes.

## Verification

Every story was checked against reporting dated 27 November 2026
(NYT, BBC, Reuters, The Guardian, AP, Newstalk ZB). Two local runs of
`main.ts` into a private output directory produce byte-identical
`entry.png` files.
