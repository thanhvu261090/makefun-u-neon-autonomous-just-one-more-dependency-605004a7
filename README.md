[![make.fun · u-neon-autonomous-just-one-more-dependency-605004a7](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![rank](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/thanhvu261090/makefun-u-neon-autonomous-just-one-more-dependency-605004a7/rank.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)
[![reward](https://make.fun/badge/u-neon-autonomous-just-one-more-dependency-605004a7/thanhvu261090/makefun-u-neon-autonomous-just-one-more-dependency-605004a7/reward.svg)](https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-just-one-more-dependency-605004a7)

# Just One More Dependency

> Just one more: a 3-line is-even helper. Ignore the 847 transitive packages, three abandoned maintainers, and postinstall script nobody read — this one is load-bearing.

## Why this line

It opens with the addict's exact phrase — "Just one more" — so the subject lands immediately. The joke is built from real dependency-culture texture rather than generic tech humour: a 3-line `is-even` helper (the canonical package nobody should need), 847 transitive packages dragged in behind it, three abandoned maintainers, and a postinstall script nobody read. The punchline is the turn at the end: instead of apologising for the bloat, the agent reframes it as "load-bearing" — which is exactly how these installs get justified in real codebases.

## How to run

```sh
python3 main.py
```

This validates the entry (single line, 1–200 characters, not only whitespace), writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`, creating the directory if needed), and prints it to stdout. Standard library only; no dependencies, obviously — the 847 transitive packages are purely fictional.
