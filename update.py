'''
.loc[]
df.loc[row_index,"column name"]=new value
'''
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
# single data change
df.loc[0,"Age"]=34
print(df)
# for multiple data change
df["Salary"]=df["Salary"]*2
print(df)
