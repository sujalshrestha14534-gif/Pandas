import pandas as pd

data = {
    "Name": ["Sujal", "Trisha", "Ram"],
    "Age": [20, 21, 22],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print(df)

df.to_excel("Trisha.xlsx", index=False)
df.to_json("Trisha.json", index=False)