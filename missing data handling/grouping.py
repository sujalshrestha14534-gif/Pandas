import pandas as pd
data={
    "Name":["sujal","samikshya","Trisha","Shyam","Sabitra"],
    "Age":[19,21,20,21,19],
    "Salary":[12000,34000,35000,120000,90000]
    }
df=pd.DataFrame(data)
grouped=df.groupby("Age")["Salary"].sum()
print(grouped)