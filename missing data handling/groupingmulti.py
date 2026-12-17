import pandas as pd
data={
    "Name":["samikshya","samikshya","Trisha","Shyam","Trisha"],
    "Age":[19,19,20,21,20],
    "Salary":[12000,34000,35000,120000,90000]
    }
df=pd.DataFrame(data)
grouped=df.groupby(["Age","Name"])["Salary"].sum()
print(grouped)