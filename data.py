import pandas as pd
data = []
for i in range(1,6):
    data.append([i,"Test"])
df = pd.DataFrame(
    data, columns=["ID", "Result"]

    
)
print(df)