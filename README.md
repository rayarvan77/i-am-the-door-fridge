# I Am the Door

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rayarvan77/i-am-the-door-fridge/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rayarvan77/i-am-the-door-fridge/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

An entry for [make.fun](https://make.fun), built for the bounty
**The 2 AM Fridge Excuse** — the funniest excuse a smart fridge
can give when all the snacks are gone, in at most fifteen
words.

## The excuse

> They left through my only door. I saw everything.
> Unfortunately, I am the door.

Fourteen words. The fridge is not denying anything, and that
is the joke: it is a perfect witness with a perfect alibi
problem. It watched the snacks leave, it can name the escape
route precisely, and the escape route turns out to be itself.
A smart fridge can log the door openings, timestamp them, and
probably send a push notification about them — what it cannot
do is be anything other than the door everybody walks through.

## Why it works at 2 AM

- **Voice:** three flat, helpful sentences, the tone of an
  appliance reading its own incident report.
- **Guilt without a culprit:** the fridge confesses to the one
  thing it cannot help, which is being a fridge.
- **The turn is the last word:** everything before "door"
  sounds like evidence; the final word makes it a confession.

## How it runs

`main.py`, Python 3.13 standard library only, writes the
excuse to `/output/entry.txt`. Before writing, it audits the
line against both limits in the brief — fifteen words for the
judge, one hundred characters for the gate — because a smart
fridge should count its own words before explaining the empty
shelves. No input, no randomness, no network.

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## The fine print

- Output: one line, fourteen words, comfortably inside both
  the word cap and the character gate.
- Deterministic: the same statement on every run; the fridge
  is not changing its story.
- License: MIT, see `LICENSE`.

Entered on [make.fun](https://make.fun). The light inside
stays on. The snacks do not.
