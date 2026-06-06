import sys
import pandas as pd

print("arguments", sys.argv)

day = int(sys.argv[1])  # Changed from sys.argv[0] to sys.argv[1]
print(f"Running pipeline for day {day}")

df = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
print(df.head())

df.to_parquet(f"output_day_{day}.parquet") 
print(f"Successfully run pipeline for day {day}") # Changed to use day variable instead of sys.argv[1]
