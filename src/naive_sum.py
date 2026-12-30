"""Each counter's pence in week.csv, asked of each tool as if every cell held a number."""
import duckdb
import pandas as pd
import polars as pl


def first_line(error):
    return type(error).__name__ + ": " + str(error).strip().splitlines()[0]


try:
    print("pandas:", pd.read_csv("week.csv").groupby("counter")["pence"].sum().to_dict())
except Exception as error:
    print("pandas:", first_line(error))
try:
    print("polars:", pl.read_csv("week.csv").group_by("counter").agg(pl.col("pence").sum()).sort("counter").rows())
except Exception as error:
    print("polars:", first_line(error))
try:
    print("duckdb:", duckdb.sql("SELECT counter, SUM(pence) FROM 'week.csv' GROUP BY counter ORDER BY counter").fetchall())
except Exception as error:
    print("duckdb:", first_line(error))
