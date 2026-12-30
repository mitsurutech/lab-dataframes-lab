"""How many days from the first sale to the last? Only a date can be taken from a date."""
import duckdb
import pandas as pd
import polars as pl

as_text = pd.read_csv("sales.csv")["day"]
try:
    print("pandas, day as text:", as_text.max() - as_text.min())
except TypeError as error:
    print("pandas, day as text: TypeError:", error)

by_pandas = pd.read_csv("sales.csv", parse_dates=["day"])["day"]
by_polars = pl.read_csv("sales.csv", try_parse_dates=True)["day"]
day_type = duckdb.sql("SELECT day FROM 'sales.csv'").types[0]
first, last = duckdb.sql("SELECT MIN(day), MAX(day) FROM 'sales.csv'").fetchall()[0]
print("pandas  day is", by_pandas.dtype, " days apart:", (by_pandas.max() - by_pandas.min()).days)
print("polars  day is", by_polars.dtype, " days apart:", (by_polars.max() - by_polars.min()).days)
print("duckdb  day is", day_type, " days apart:", (last - first).days)
