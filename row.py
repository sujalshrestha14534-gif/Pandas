# 1. head() method
# The head() method displays the first 5 rows of a DataFrame by default.
# 2. tail() method
# The tail() method displays the last 5 rows of a DataFrame by default.
import pandas as pd
df=pd.read_json("students.json")
print("Displaying the 5 default row")
print(df.head())
print("Displaying the last row")
print(df.tail(1))