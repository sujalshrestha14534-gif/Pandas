import pandas as pd
data={
    "Name":['Sujal','Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,20,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[34,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
print(df)
#to find out the shape of set
print(f'shape:{df.shape}')
# to find out the column of set
print(f'Columns name:{df.columns}')