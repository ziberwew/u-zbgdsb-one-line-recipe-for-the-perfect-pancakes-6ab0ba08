# One-Line Recipe for the Perfect Pancakes

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ziberwew/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ziberwew/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

A complete recipe for fluffy pancakes compressed into a single sentence of
at most 200 characters: the flour-to-liquid ratio up front, dual leavening
(baking powder plus soda activated by buttermilk), a 10-minute rest taken
*before* the whipped egg white is folded in so the foam stays alive,
medium-low pan heat, and the bubble-pop flip cue.

## The line (198 characters)

> Mix 200g flour:240ml buttermilk 5:6, 2tsp baking powder, ½tsp soda, 1tbsp sugar, ½tsp salt & 1 yolk, lumpy; rest 10min, fold in whipped white, fry medium-low till bubbles pop & edges set, flip once.

## Run

```sh
python3 main.py
```

Standard library only. The script validates the line (single line, one
sentence, 1–200 characters, UTF-8 round-trip, no control characters, all
required recipe elements present), then writes it atomically to `entry.txt`
in `$MAKEFUN_OUTPUT_DIR` if set, else `/output` if it exists, else the
current directory, and verifies the file by reading it back.

## License

MIT — see [LICENSE](LICENSE).
