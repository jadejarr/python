import pandas as pd

# Optional: display settings
pd.set_option('display.max_rows', 50)
pd.set_option('display.max_columns', 50)

# Read CSV
table = pd.read_csv('data.csv')

print("First 5 rows:")
print(table.head())

print("\nLast 5 rows:")
print(table.tail())
