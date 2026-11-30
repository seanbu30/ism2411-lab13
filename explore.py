#Exercise 1
import pandas as pd

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2
south = df[df["region"] == "South"]

print(len(south))
print(south.head())

#Exercise 3
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

#Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())

#Exercise 5
df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())
print(df["per_unit"].mean())

#Exercise 6
print(df["region"].unique())
print(df["region"].value_counts())

#Exercise 7
subset = df[["region", "product", "revenue"]]

print(subset.shape)

#Exercise 8
df.to_csv("data/explored.csv", index=False)

#Self Assessment
# --- Self-Assessment ---
# 1. A boolean filter just checks each row and asks "does this match what
#    I want, yes or no." Then it only keeps the rows that said yes. It's
#    basically telling the data to only show me certain rows instead of
#    me scrolling through everything myself.
#
# 2. df["revenue"] gives just that column by itself. df[["revenue"]] gives
#    the same column but still shaped like a table with one column in it.
#    It matters if you want to keep treating it like a table later, like
#    adding more columns to it, a single column alone can't really do that.
#
# 3. The biggest reason is speed. Excel gets slow or just freezes
#    up once you have thousands of rows and a bunch of filters going at
#    once, but pandas handles it almost instantly. It's also easier to
#    just rerun the same code on a new file instead of redoing everything
#    by hand again.