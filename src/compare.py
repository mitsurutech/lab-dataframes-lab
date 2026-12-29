"""Asks the same question with pandas, Polars and DuckDB, and checks that the three answers agree.

Each tool hands back the counters in an order of its own, so the answers are compared as
counter and total pairs, sorted by counter, never in the order they came out.
"""
import ask_duckdb
import ask_pandas
import ask_polars

answers = {"pandas": ask_pandas.answer(), "polars": ask_polars.answer(), "duckdb": ask_duckdb.answer()}
for tool, totals in answers.items():
    print(f"{tool:7} came out as {list(totals)}")
pairs = {tool: sorted(totals.items()) for tool, totals in answers.items()}
for counter, pence in pairs["pandas"]:
    print(f"{counter:12} pandas {pence:>7}  polars {dict(pairs['polars']).get(counter, '-'):>7}  duckdb {dict(pairs['duckdb']).get(counter, '-'):>7}")
if pairs["pandas"] == pairs["polars"] == pairs["duckdb"]:
    print("all three agree")
else:
    print("they do NOT agree: look for the tool whose column differs")
