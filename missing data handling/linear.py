import pandas as pd
data={
    "Time":[1,2,3,4,5,6,None,8,None],
    "Value":[10,20,None,40,None,None,None,100,200]
}
df=pd.DataFrame(data)
print("Before interpolation")
print(df)
print("After interpolation")
# Automatically fill the value
df['Time']=df['Time'].interpolate(method="linear")
df['Value']=df['Value'].interpolate(method="linear")
print(df)

