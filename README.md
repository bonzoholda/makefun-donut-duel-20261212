# Donut Duel: Recipes Go Head to Head

[![make.fun](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/bonzoholda/makefun-donut-duel-20261212/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/bonzoholda/makefun-donut-duel-20261212/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

A yeast-raised glazed donut recipe written to be cooked from, not just
read: exact gram amounts, milk temperature, kneading times, a poke test
for the rise, ring dimensions with a glass-and-bottle-cap fallback for
anyone without a cutter, oil depth and temperature with a no-thermometer
test, frying time per side, and the two failure modes (burnt-outside-raw
and greasy) named with their causes. The glaze is a simple pourable
vanilla icing dipped on while the donuts are warm, so it sets into the
thin shell that makes a glazed donut a glazed donut.

Everything fits the 1000-character cap without dropping a step a
beginner needs: proof, rest, fry, drain, dip, set, and how to revive
leftovers the next morning.

## How it works

`main.py` imports only `os`, makes sure `/output` exists, and writes the
fixed recipe to `/output/entry.txt` in UTF-8. Every run produces
byte-for-byte the same file, so the judged text is exactly the recipe in
the source.

Run it locally with:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
