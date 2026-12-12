import pandas as pd

# Sample dataset with repeated string values
df = pd.DataFrame({
    "order_id": range(1, 100_001),
    "priority": ["Low", "Medium", "High", "Critical"] * 25_000,
})

# 1. Compare memory usage before and after
print("String memory (bytes):", df["priority"].memory_usage(deep=True))

priority_type = pd.CategoricalDtype(
    categories=["Low", "Medium", "High", "Critical"],
    ordered=True
)
df["priority"] = df["priority"].astype(priority_type)

print("Category memory (bytes):", df["priority"].memory_usage(deep=True))

# 2. Sort and filter using logical order (instead of alphabetical)
high_and_up = df[df["priority"] >= "High"]
print("\nFiltered rows count:", len(high_and_up))
print("Max priority:", df["priority"].max())  # Returns 'Critical', not 'Medium'

# 3. Built-in validation against typos
try:
    df.loc[0, "priority"] = "Urgent"  # Not in defined categories
except TypeError as e:
    print("\nValidation error caught:", e)
