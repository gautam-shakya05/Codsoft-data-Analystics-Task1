# # import pandas as pd

# # df = pd.read_csv("dataset/sales_data.csv")


# # print(df.head())


# # print("\nDataset Information:")
# # print(df.info())


# # print("\nMissing Values:")
# # print(df.isnull().sum().to_string)

# # print("\nColumn Names:")
# # print(df.columns.tolist())

# # print("\nDuplicate Records:")
# # print(df.duplicated().sum())





# import pandas as pd

# df = pd.read_csv("dataset/sales_data.csv")

# print("Original Dataset:")
# print(df.head())

# df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")
# df = df.drop_duplicates()

# df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
# df = df.drop_duplicates()

# df["City"] = df["City"].str.strip().str.title()

# df["Order_Date"] = pd.to_datetime(df["Order_Date"])
# print("\nCleaned Dataset:")
# print(df)

# print("\nMissing Values After Cleaning:")
# print(df.isnull().sum())

# print("\nDuplicate Records After Cleaning:")
# print(df.duplicated().sum())

# df.to_csv("output/cleaned_sales_data.csv", index=False)

# print("\nCleaned dataset saved successfully !")


import pandas as pd

# Load original dataset
df = pd.read_csv("dataset/sales_data.csv")

print("Original Rows:", len(df))

# 1. Fill missing customer names
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")

# 2. Fill missing quantity with median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Correct city names
df["City"] = df["City"].str.strip().str.title()

# 5. Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Check cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicates
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Save cleaned dataset
df.to_csv("output/cleaned_sales_data.csv", index=False)

print("\nDataset cleaned and saved successfully!")
