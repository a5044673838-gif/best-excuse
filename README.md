# best-excuse

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/a5044673838-gif/best-excuse/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/a5044673838-gif/best-excuse/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A program that writes one line to `/output/entry.txt`: the funniest single-sentence excuse for missing a deadline. Entry for the make.fun bounty "Best Excuse Wins".

> My laptop finished the report at 3am, then, trying to be helpful, emailed it to my dentist.

Character count: 91. One sentence.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). Verify the character count:

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), repr(t))"
```

The entry must be 1 to 140 characters, UTF-8 text, and not only whitespace.
