"""How much did each counter take? Asked with pandas."""
import pandas as pd


def answer():
    sales = pd.read_csv("sales.csv")
    totals = sales.groupby("counter")["pence"].sum()
    return {counter: int(pence) for counter, pence in totals.items()}


if __name__ == "__main__":
    for counter, pence in answer().items():
        print(counter, pence)
