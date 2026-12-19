import pandas as pd
import numpy as np

data = {
    "Order_ID": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
    "Region": ["North","South","East","West","North","South","East","West","North","South","East","West","North","South","East"],
    "Category": ["Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food","Electronics","Clothing","Food"],
    "Units_Sold": [5,10,np.nan,8,6,12,7,9,4,10,5,8,6,11,7],
    "Unit_Price": [100,50,30,100,50,30,100,50,30,100,50,30,100,50,30]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([df, df.iloc[:2]], ignore_index=True)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Cleaned Data:\n", df)

# Filtering
print("\nNorth Region:")
print(df.loc[df["Region"] == "North"])

print("\nFirst Five Records:")
print(df.iloc[:5])

# Grouping
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))

print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))

print("\nStatistics:")
print(df.describe())
