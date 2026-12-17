import pandas as pd
data={
    "Name":['Sujal','Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,20,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[34,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
print("Sample data frame")
print(df)
print("With bonus")
df["Bonus"]=df["Salary"]*0.1
print(df)
print("Bonus only")
print(df['Bonus'])
'''
using insert() method
df.insert(location,"column name", some data)
'''
print("After modification")
df.insert(1,"Emlpoyee id",[3,4,5,6,7,7,8,9])
print(df)