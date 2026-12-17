import pandas as pd
data={
    "Name":['Sujal','Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,20,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[34,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
print(df)
print("Filtering the data which salary is above 5000 and less than 10000")
high_salary=df[(df['Salary']>4000) & (df['Salary']<10000)]
print(high_salary)
condtion=df[(df['Salary']>4000) & (df['Age']<20)]
print(high_salary)