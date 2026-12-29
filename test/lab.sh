#!/usr/bin/env bash
# What compose.yaml's header and the README promise, checked through docker exec as the
# platform's terminal types it, in the order the lesson runs it. pandas sorts its groups by name;
# Polars and DuckDB hand theirs back in an order that can change between runs, so their lines are
# held as a set and everything else exactly. Run by check.sh.
set -euo pipefail
: "${NET:?run through test/check.sh}"
: "${DATA:?run through test/check.sh}"
probe() { docker run --rm --network "$NET" lab-check-probe bash -c "$1"; }
in_lab() { docker exec "$DATA" "$@"; }
same() { # same <what> <expected> <actual>
  [ "$2" = "$3" ] || { printf 'unexpected %s:\n%s\nwanted:\n%s\n' "$1" "$3" "$2" >&2; exit 1; }
}
sorted() { printf '%s\n' "$1" | sort; }

echo "- src/ holds exactly the files the compose file writes, and the data is made at start"
for f in make_data.py look.py ask_pandas.py ask_polars.py ask_duckdb.py compare.py; do
  diff <(docker exec "$DATA" cat "/tmp/$f") "$ROOT/src/$f"
done
same "ls" "$(printf '%s\n' ask_duckdb.py ask_pandas.py ask_polars.py compare.py look.py make_data.py sales.csv)" "$(in_lab ls)"
same "head" "day,counter,item,qty,pence
2026-09-22,Main hall,soup,1,250
2026-09-20,Sports hall,toastie,1,320
2026-10-30,Sports hall,water,2,180" "$(in_lab head -n 4 sales.csv)"

echo "- nothing in the lab reaches the internet"
if in_lab python3 -c "import urllib.request; urllib.request.urlopen('https://example.com', timeout=4)" 2>/dev/null; then
  echo "the lab reached the internet" >&2; exit 1
fi
probe 'if curl -s -m 4 -o /dev/null https://example.com; then echo "the lab reached the internet" >&2; exit 1; fi'

echo "- pandas reads 6,000 rows and 5 columns"
same "look.py" "rows and columns: (6000, 5)
          day      counter     item  qty  pence
0  2026-09-22    Main hall     soup    1    250
1  2026-09-20  Sports hall  toastie    1    320
2  2026-10-30  Sports hall    water    2    180
3  2026-11-08  Sports hall    water    1     90
4  2026-09-17    Main hall  toastie    1    320
day          str
counter      str
item         str
qty        int64
pence      int64
dtype: object" "$(in_lab python3 look.py)"

echo "- the three tools give the same totals, in pence"
totals="Library 262910
Main hall 665060
Sports hall 399670"
same "ask_pandas.py" "$totals" "$(in_lab python3 ask_pandas.py)"
same "ask_polars.py, sorted" "$totals" "$(sorted "$(in_lab python3 ask_polars.py)")"
same "ask_duckdb.py, sorted" "$totals" "$(sorted "$(in_lab python3 ask_duckdb.py)")"
compared=$(in_lab python3 compare.py)
same "compare.py's last four lines" "Library      pandas  262910  polars  262910  duckdb  262910
Main hall    pandas  665060  polars  665060  duckdb  665060
Sports hall  pandas  399670  polars  399670  duckdb  399670
all three agree" "$(printf '%s\n' "$compared" | tail -n 4)"
same "compare.py's pandas order" "pandas  came out as ['Library', 'Main hall', 'Sports hall']" "$(printf '%s\n' "$compared" | head -n 1)"
for tool in polars duckdb; do
  printf '%s\n' "$compared" | grep -Eq "^$tool  came out as \[('(Library|Main hall|Sports hall)'(, )?){3}\]$" \
    || { echo "no order line for $tool in: $compared" >&2; exit 1; }
done

echo "- make_data.py makes a bigger file when asked"
same "make_data.py" "wrote 200000 rows to big.csv" "$(in_lab python3 make_data.py 200000 big.csv)"
same "wc" "200001 big.csv" "$(in_lab wc -l big.csv)"
