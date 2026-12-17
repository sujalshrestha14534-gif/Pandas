import pandas as pd
data={
    "Name":["sujal","samikshya","Trisha","Shyam","Sabitra"],
    "Age":[19,21,20,47,43],
    "Salary":[12000,34000,35000,120000,90000]
    }
df=pd.DataFrame(data)
avg_salary=df["Salary"].mean()
print(avg_salary)
avg_salary=df["Salary"].max()
print(avg_salary)
avg_salary=df["Salary"].min()
print(avg_salary)
avg_salary=df["Salary"].sum()
print(avg_salary)
avg_salary=df["Salary"].product()
print(avg_salary)