"""The type each tool gives each column of a file, read with no help.

    python3 show_types.py sales.csv
    python3 show_types.py week.csv
"""
import sys

import duckdb
import pandas as pd
import polars as pl

name = sys.argv[1] if len(sys.argv) > 1 else "sales.csv"
by_pandas = pd.read_csv(name).dtypes
by_polars = pl.read_csv(name).schema
table = duckdb.sql(f"SELECT * FROM '{name}'")
by_duckdb = dict(zip(table.columns, table.types))
print(f"{'column':8} {'pandas':8} {'polars':8} duckdb")
for column in by_pandas.index:
    print(f"{column:8} {str(by_pandas[column]):8} {str(by_polars[column]):8} {by_duckdb[column]}")
