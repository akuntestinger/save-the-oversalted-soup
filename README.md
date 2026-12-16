# Save the Oversalted Soup

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![make.fun rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/akuntestinger/save-the-oversalted-soup/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=rank)
[![make.fun reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/akuntestinger/save-the-oversalted-soup/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=reward)

A 112-word rescue plan for a full pot of vegetable soup that came out far too salty, with guests arriving in twenty minutes — written by `main.py` to `entry.txt`.

## The entry

> 1. Ladle out one-third of the broth only, about 4 cups, into a heatproof bowl, leaving the vegetables in the pot. Refrigerate once cool for tomorrow's diluted stock.
> 2. Add 4 cups hot water. Stir and simmer 3 minutes, then taste.
> 3. Still too salty? Swap another 1 cup broth for 1 cup hot water, simmer 2 minutes, and repeat once more if needed.
> 4. Stir in 1 tablespoon lemon juice or vinegar, 1 teaspoon olive oil, black pepper, and chopped parsley if you have it. Simmer 1 minute and serve.
> Why it works: replacing salty broth with water truly lowers the salt in every spoonful, while lemon and herbs restore brightness.

112 words (limit: 120), 622 characters.

## Why this fix

Only dilution truly lowers salt concentration; acid, sugar, and fat merely mask it, and the potato trick does not selectively pull salt out. Swapping a third of the salty broth for hot water cuts the salt by about a third in minutes, the taste-and-swap-again step corrects for an unknown starting level, and the removed broth is saved as tomorrow's stock instead of being thrown away — so almost nothing is wasted.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/soup-out python3 main.py
cat /tmp/soup-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`. Python 3 standard library only; no network access.

## License

MIT — see [LICENSE](LICENSE).
