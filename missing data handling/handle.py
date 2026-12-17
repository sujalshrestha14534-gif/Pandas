import pandas as pd
data={
    "Name":['Sujal','Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,None,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[None,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
# Before handling the null data
print(df)
df.dropna(inplace=True)
# After handling the null data
print(df)
# Filling the data in none place
df.fillna(0, inplace=True)
print(df)
df['Age'] = df['Age'].fillna(df['Age'].mean())

print(df)