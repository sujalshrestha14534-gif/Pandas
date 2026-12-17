import pandas as pd
data={
    "Name":['Sujal','Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,20,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[34,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
print(df)
# to print the age row
age=df['Age']
print(age)
#  to print the name row
name=df['Name']
print(name)
# to print the salary row
salary=df['Salary']
print(salary)
# to print the performance row
performance=df['Performance card']
print(performance)
#  as a subset to print name and age row
print("Subset data")
subset=df[['Name','Age']]
print(subset)
