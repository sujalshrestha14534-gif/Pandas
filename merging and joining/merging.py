# pd.merge(df1,df2, on="Column name",how="Type of data join")
import pandas as pd
df_customer=pd.DataFrame({
    "Name":["Trisha","Samikshya","Sanvi","Sumit"],
    "Age":[20,21,19,12],
    "Order_amount":[1220,560,900,750]
})
df_order=pd.DataFrame({
    "Customer_id":[101,102,104,567],
    "Order_amount":[1220,560,900,750]
})

df_merged=pd.merge(df_customer,df_order, on="Order_amount",how="inner")
print(df_merged)
df_merged=pd.merge(df_customer,df_order, on="Order_amount",how="outer")
print(df_merged)
