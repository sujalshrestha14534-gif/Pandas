# To sort the data
# df.sort_values(by="column name", True/False, inplace=True)
import pandas as pd
data={
    "Name":["sujal","samikshya","Trisha","Shyam","Sabitra"],
    "Age":[19,21,20,47,43],
    "Salary":[12000,34000,35000,120000,90000]
    }
df=pd.DataFrame(data)
print("Before ascending")
print(df)
print("After ascending")
df.sort_values(by="Salary", ascending=True, inplace=True)
print(df)
