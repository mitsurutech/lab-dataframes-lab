"""Makes sales.csv: a term of sales at a college cafe's three counters, the same every time.

    python3 make_data.py                  6,000 rows into sales.csv
    python3 make_data.py 2000000 big.csv  as many rows as you ask for, into the file you name

One row is one sale: the day, the counter, the item, how many and what it cost in pence.
Money is kept in whole pence, so a total is exact in every tool.
"""
import csv
import os
import random
import sys
from datetime import date, timedelta

PRICES = {"tea": 120, "coffee": 180, "water": 90, "cookie": 85, "toastie": 320, "soup": 250}
COUNTERS = ["Main hall", "Library", "Sports hall"]

rows = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
name = sys.argv[2] if len(sys.argv) > 2 else "sales.csv"
rng = random.Random(2026)
first = date(2026, 9, 7)
# Written under another name and then renamed, so nobody ever reads a half-written file.
part = name + ".part"
with open(part, "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["day", "counter", "item", "qty", "pence"])
    for _ in range(rows):
        day = first + timedelta(days=rng.randrange(70))
        counter = rng.choices(COUNTERS, weights=[5, 2, 3])[0]
        item = rng.choices(list(PRICES), weights=[4, 5, 3, 4, 2, 2])[0]
        qty = rng.choices([1, 2, 3], weights=[7, 2, 1])[0]
        out.writerow([day.isoformat(), counter, item, qty, qty * PRICES[item]])
os.replace(part, name)
print("wrote", rows, "rows to", name)
