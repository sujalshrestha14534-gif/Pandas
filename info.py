import pandas as pd
df=pd.read_json("websites.json")
print("Displaying the list")
print(df.info())