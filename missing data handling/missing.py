# To find out the missing data 
import pandas as pd
data={
    "Name":[None,'Trisha','Samikshya','Sabitra','Shyam','Sumit','Uma','Rabin'],
    "Age":[19,20,None,43,47,19,40,44],
    "Salary":[3444,3222,4445,33232,4332,44343,23323,2332],
    "Performance card":[None,56,90,92,45,67,78,90]
}
df=pd.DataFrame(data)
print(df)
print(df.isnull().sum())