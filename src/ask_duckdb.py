"""How much did each counter take? Asked with DuckDB, in SQL, straight from the file."""
import duckdb


def answer():
    rows = duckdb.sql("SELECT counter, SUM(pence) FROM 'sales.csv' GROUP BY counter").fetchall()
    return {counter: int(pence) for counter, pence in rows}


if __name__ == "__main__":
    for counter, pence in answer().items():
        print(counter, pence)
