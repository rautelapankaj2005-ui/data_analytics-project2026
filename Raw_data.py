import pandas as pd
df = pd.read_csv(r"c:\Users\Samyak\Downloads\SQL_Sales.csv")
print(df.head(201))
print(df.isnull().sum())
# Fill missing numerical values with median
df.fillna(df.select_dtypes(include='number').median(), inplace=True)

# Fill missing text values with mode
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].fillna(df[col].mode()[0])
    print(df.duplicated().sum())
category_revenue = df.groupby('category')['total_price'].sum()
print(category_revenue)
category_revenue = df.groupby(
    'category', as_index=False
)['total_price'].sum()

category_revenue = category_revenue.sort_values(
    by='total_price', ascending=False
)

print(category_revenue)
import matplotlib.pyplot as plt

plt.bar(category_revenue['category'],
        category_revenue['total_price'])

plt.xlabel('Category')
plt.ylabel('Total Revenue')
plt.title('Category Wise Revenue')

plt.show()
sorted_data = df.sort_values(
    by=['category', 'total_price'],
    ascending=[True, False]
)

print(sorted_data)
print(sorted_data.head())
numeric_data = df.select_dtypes(include='number')
correlation = numeric_data.corr()

print(correlation)
import seaborn as sns
import matplotlib.pyplot as plt

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Matrix')
plt.show()
df.to_csv("Cleaned_Sales_Data.csv", index=False)
df.to_csv("Cleaned_Sales_Data.csv", index=False)

print("File Saved Successfully!")

# print("Cleaned Dataset Saved Successfully!")
# revenue = df.groupby(
#     'category', as_index=False
# )['total_price'].sum()

# revenue.to_excel("Category_Revenue.xlsx", index=False)