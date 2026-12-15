import pandas as pd
import random
customers=[
    "Rahul Sharma","Priya Singh","Aman Yadav",
    "Neha kapoor","Mohit Verma","Anjali Gupta"
]
cities=[
    "Delhi","Mumbai","Lucknow",
    "Jaipur","Chandigarh"
]
products={
    "Kurti":("Women Wear",799,500),
    "Gown":("Women Wear",2499,1800),
    "saree":("Traditional",1999,1400),
    "Jeans":("Men Wear",1499,1000),
    "Shirt":("Men Wear",899,550),
    "T-shirt":("Men Wear",599,350)
}
Data=[]
for order_id in range(1001,1051):
    product=random.choice(list(products.keys()))
    category,unit_price,cost_price=products[product]
    Data.append([
        order_id,
        random.choice(customers),
        random.choice(cities),
        product,
        category,
        random.randint(1,5),
        unit_price,
        cost_price
    ])
    df=pd.DataFrame(
        Data,
        columns=[
            "order_id",
            "Customer_Name",
            "City",
            "Product",
            "Category",
            "Quantity",
            "Unit_Price",
            "Cost_Price"
    ]
)
print(df.head(50))
print(len(df))
df.to_excel("Sales.xlsx",index=False)
print("Successfully")
df=pd.read_excel("Sales.xlsx")
df["Revenue"]=df["Quantity"]*df["Unit_Price"]
print(df.head(50))
df.to_excel("Sales.xlsx",index=False)
print("Successfully")
df=pd.read_excel("Sales.xlsx")
df["Profit"]=(df["Unit_Price"]-df["Cost_Price"])*df["Quantity"]
print(df.head(50))
df.to_excel("Sales.xlsx",index=False)
print("Successfully")
df.groupby("City")["Unit_Price"].sum()
print(df)
pk=df.groupby("Customer_Name")["Cost_Price"].sum()
print(pk)
x=df.groupby("City")["Quantity"].sum()
print(x)

print(df.shape)
print(df.size)
print(df.info)
print(df.describe)
p=df["Revenue"].sum()
print(p)
df.to_excel("Sales.xlsx",index=False)
print("Successfully")
print(df.head(5))
m=df.groupby("City")["Revenue"].sum()
print(m.head(5))
# import numpy as np
# pl=np.mean("Sales")
# print(pl)
df.groupby("City")["Revenue"].sum()
print(df)
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("Sales.xlsx")
# x=df.groupby("Product")["Revenue"].sum()
# plt.pie(x.values,labels=x.index)
# plt.title("Revenue Analytics Product")
# plt.show()
# x=df.groupby("City")["Revenue"].sum()
# plt.pie(x.values,labels=x.index)
# plt.title("Revenue Analytics by City")
# plt.show()
# x=df.groupby("Category")["Revenue"].sum()
# plt.pie(x.values,labels=x.index)
# plt.title("Revenue Analytics by Category")
# plt.show()
x=df.groupby("Product")["Revenue"].sum()
y=df.groupby("Product")["Product"].sum()
x_axis_name=plt.xlabel("product")
y_axis_name=plt.ylabel("Revenue")
plt.bar(x,y)
plt.title("Revenue Analytics Product")
plt.show()
import _mysql_connector
print("sucessfull")