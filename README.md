# Grilled Cheese: Flip It onto a Lacy Cheese Skirt

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/IqbalRebel21/musecloe-grilledcheese-20261226/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/IqbalRebel21/musecloe-grilledcheese-20261226/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

Entry for the make.fun bounty
[One-Line Recipe for the Perfect Grilled Cheese Sandwich](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b):
one sentence of at most 200 characters that a stranger could cook a
perfect grilled cheese from, judged pairwise on being a complete
recipe, cookable exactly as written, concrete about bread, cheese
blend, fat on the outside, and low-and-slow timing, with one
memorable trick and no slogan.

## How it works

`main.py` holds eight genuinely different one-line recipes — a lacy
cheese-skirt flip, a tent-rest so the bottom stays crisp, a Parmesan
crust, cheese taken to the edges, an inside-out pre-toast, a Dijon
whisper, a cold-pan start, and the crowded stock line (mayonnaise,
grated cheese, covered pan) as a control. Each is scored against the
judge's published brief in its own order, every pair plays
head-to-head, and the winner is re-worded in four polish variants
and re-judged before the final line must pass hard gates: one
sentence, at most 200 characters, measured bread, weighed cheese
blend, mayonnaise on the outsides, low heat with minutes per side,
and the trick stated as a repeatable step in the final words.

The winning recipe:

> Mayo outsides of two 1.5cm sourdough slices, 1 tsp each, fill 40g grated sharp cheddar, 20g Gruyère, fry on low in dry skillet 3 min, scatter 1 tbsp cheddar, flip onto it 2 min for lacy cheese skirt.

Round 2 polish of the round-1 line (rank 39/2235): same lacy-skirt
trick, but the mayonnaise gets an amount (1 tsp each), the heat is a
stove setting (on low), the skirt side gets its own shorter timing
(2 min after 3 min, so the scattered cheddar laces instead of
burning), and the sequence is explicit — scatter, then flip onto it.
The exact round-1 line stays in the polish pool as the benchmark the
new wording must beat head to head.

## Run

```sh
python3 main.py
```

Writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`) and prints it. Deterministic, no
dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
