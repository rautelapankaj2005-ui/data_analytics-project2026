# import _mysql_connector as sql
# import mysql.connector
# print("successfully")
# connection = mysql.connector.connect( 
# host="localhost", 
# user="root",
# password="Root123", 
# database="retail_analytics"
# )
# # print("Connected Successfully!")

# import mysql.connector

# connection = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Root123",
#     database="Retail_Analytics"
# )

# cursor = connection.cursor()

# cursor.execute("SHOW TABLES")

# for table in cursor.fetchall():
#     print(table)

# cursor.close()
# connection.close()
# print("connection connected successfully")
# import pandas as pd
# df=pd.read_csv("Sales.csv")
# print(df.head(5))
# import pandas as pd
# df = pd.read_csv("sales.csv")
# print(len(df))
# import mysql.connector
# connection = mysql.connector.connect(
# host="localhost",
# user="root",
# password="Root123",
# database="retail_analytics"
# )
# print("connection successful")

# # connection.close()

# cursor = connection.cursor()
# print("cursor created")
# cursor.execute("SHOW TABLES")
# for table in cursor.fetchall():
#   print(table[0])   

# # for index, row in df.iterrows():

# #    print(row["Revenue"] , row["City"] , row["Profit"] , row["Customer_Name"])
# print(df.head(10).to_string(index=False))

# # df.itterrow()

# # insert querryies

# query =""" INSERT INTO sales
# (order_id,Customer_Name,City,Product,Category,Quantity,Unit_Price,Cost_Price,Revenue)
# values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
# first_row = df.iloc[0]
# query,
# ( int(first_row["order_id"]),
#  first_row["Customer_Name"],first_row["City"],first_row["Product"],
#  first_row["Category"],int(first_row["Quantity"]),int(first_row["Unit_Price"]),
#  int(first_row["Cost_Price"]),int(first_row["Revenue"]))

# values =(
# int(first_row["order_id"]),
# first_row["Customer_Name"],first_row["City"],
# first_row["Product"],first_row["Category"],int(first_row["Quantity"]),
# int(first_row["Unit_Price"]),int(first_row["Cost_Price"]),int(first_row["Revenue"]))

# cursor.execute(query, values)
# connection.commit()
import pandas as pd
import mysql.connector

# ==========================
# Read Excel File
# ==========================
df = pd.read_csv(r"C:\Users\Samyak\Desktop\Retail_Analytics Project\Sales.csv")

print(f"Total Rows in Excel : {len(df)}")

# ==========================
# MySQL Connection
# ==========================
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root123",
    database="retail_analytics"
)

print("✅ Connection Successful")

cursor = connection.cursor()

# ==========================
# SQL Query
# ==========================
query = """
INSERT INTO sales
(order_id,Customer_Name, City, Product, Category,
Quantity, Unit_Price, Cost_Price, Revenue, Profit)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# ==========================
# Insert All Rows
# ==========================
for index, row in df.iterrows():

    values = (
        int(row["order_id"]),
        # row["Order_Date"],
        row["Customer_Name"],
        row["City"],
        row["Product"],
        row["Category"],
        int(row["Quantity"]),
        int(row["Unit_Price"]),
        int(row["Cost_Price"]),
        int(row["Revenue"]),
        int(row["Profit"]),
        
    )

    cursor.execute(query, values)

# ==========================
# Save Changes
# ==========================
connection.commit()

print(f"✅ {cursor.rowcount} row(s) inserted successfully.")

# ==========================
# Close Connection
# ==========================
cursor.close()
connection.close()

print("✅ Connection Closed")