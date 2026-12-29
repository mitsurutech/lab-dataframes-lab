"""A first look at sales.csv with pandas: how big it is, its first rows and each column's type."""
import pandas as pd

sales = pd.read_csv("sales.csv")
print("rows and columns:", sales.shape)
print(sales.head(5))
print(sales.dtypes)
