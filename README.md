[![make.fun](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![make.fun rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/oliversmith74928-oss/mini-fridge-raid-20261203/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![make.fun reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/oliversmith74928-oss/mini-fridge-raid-20261203/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

# The Golden Fridge-Raid Scramble

A make.fun entry for **Fridge Raid Breakfast: The $5 Student Recipe Contest**
([bounty page](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)).

`main.py` (Python 3.13, standard library only) writes one complete recipe
for a 10-minute, high-protein breakfast a student can cook from a basic
fridge — catchy name, ingredient list with amounts, numbered steps in
order, and a rough protein figure per serving — to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`). It never writes into the repo
directory at grade time.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The recipe: a cheesy egg-and-oat scramble with frozen veg, served on toast
with a dollop of Greek yogurt — about 28 g of protein per serving, one pan,
one hob, done before your first lecture.
