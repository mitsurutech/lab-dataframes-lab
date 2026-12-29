"""How much did each counter take? Asked with Polars."""
import polars as pl


def answer():
    sales = pl.read_csv("sales.csv")
    totals = sales.group_by("counter").agg(pl.col("pence").sum())
    return {counter: int(pence) for counter, pence in totals.iter_rows()}


if __name__ == "__main__":
    for counter, pence in answer().items():
        print(counter, pence)
