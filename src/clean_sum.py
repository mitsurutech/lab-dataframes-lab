"""Each counter's pence in week.csv, every cell that is not a whole number read as missing."""
import duckdb
import pandas as pd
import polars as pl

week = pd.read_csv("week.csv")
week["pence"] = pd.to_numeric(week["pence"], errors="coerce").astype("Int64")
by_pandas = week.groupby("counter")["pence"].sum()
missing_pandas = int(week["pence"].isna().sum())

week = pl.read_csv("week.csv").with_columns(pl.col("pence").cast(pl.Int64, strict=False))
by_polars = dict(week.group_by("counter").agg(pl.col("pence").sum()).iter_rows())
missing_polars = week["pence"].null_count()

by_duckdb = dict(duckdb.sql("SELECT counter, SUM(TRY_CAST(pence AS INTEGER)) FROM 'week.csv' GROUP BY counter").fetchall())
missing_duckdb = duckdb.sql("SELECT COUNT(*) - COUNT(TRY_CAST(pence AS INTEGER)) FROM 'week.csv'").fetchall()[0][0]

print("missing pence:  pandas", missing_pandas, " polars", missing_polars, " duckdb", missing_duckdb)
for counter in sorted(by_duckdb):
    print(f"{counter:12} pandas {by_pandas[counter]!s:>5}  polars {by_polars[counter]!s:>5}  duckdb {by_duckdb[counter]!s:>5}")
