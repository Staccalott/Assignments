import pandas as pd
import numpy as np

file = pd.read_csv(r"C:\Users\LENOVO\OneDrive\المستندات\PYTHON\ASSIGNMENTS\Assignment_6_sales_data.csv")
df = pd.DataFrame(file)





# INSPECTING THE FILE

# Print data 
print(df)

# Print the data type
print("Data Type:", df.dtypes)

# Print initial dataframe
print(df.info())

# Print data head... 10 lines too
print("\nFirst ten rows:", "\n",df.head(10))

# Print data tail... 10 lines too
print("\nLast ten rows:", "\n",df.tail(10))

# Count missing column
missing_count = df.isnull().sum()
print("\nMissing Values Count:", "\n", missing_count)



# FILLING THE MISSING VALUES AND CLEANING

# Fill missing values in "customer name"
df['customer name'].fillna('Unknown', inplace= True)
print(df['customer name'])

# Fill in the missing values in "gender"
df['gender'].fillna('Unknown', inplace= True)

#  Fill missing values in "age" with the median age
median_age = df['age'].median()
df['age'] = df['age'].fillna(median_age)

# Fill in the missing values for "price" with median_price
median_price = df['price'].median()
df['price'].fillna(median_price, inplace=True)

# Fill in the missing values for "quantity" with mode_quantity
median_quantity = df['quantity'].median()
df['quantity'].fillna(median_quantity, inplace= True)

# Fill in the missing values in Email with 'unknown@example.com'
df['email'].fillna('unknown@example.com', inplace=True)

# Check duplicates 
duplicate_files = df.duplicated().sum()
print(f"\nDUPLICATE FILES: {duplicate_files}")

# For Purchase date, we Coerce to datetime, find mode of valid dates, and fill invalid/missing dates
df['purchase-date'] = pd.to_datetime(df['purchase-date'], errors='coerce')
# Find the mode of the valid dates. If no valid dates exist (mode is empty), use NaT.
mode_date = df['purchase-date'].mode()[0] if not df['purchase-date'].mode().empty else pd.NaT
df['purchase-date'] = df['purchase-date'].fillna(mode_date)
# Convert the 'purchase-date' column to date only
df['purchase-date'] = df['purchase-date'].dt.date

# category: Normalize to 'Clothing', 'Furniture', 'Electronics', 'Other'
def clean_category(cat):
    if pd.isna(cat) or cat is None:
        return 'Unknown'
    cat = str(cat).lower().replace(' ', '').strip()
    if 'cloth' in cat:
        return 'Clothing'
    elif 'furnitur' in cat:
        return 'Furniture'
    elif 'electron' in cat:
        return 'Electronics'
    else:
        return 'Other'

df['category'] = df['category'].apply(clean_category)




# TRANSFORM THE FILE

# Calculate total sales: price * quantity
df['total_sale'] = df['price'] * df['quantity']

# Aggregate total sales by category and gender
transformed_df = df.groupby(['category', 'gender'])['total_sale'].sum().reset_index()
transformed_df.rename(columns={'total_sale': 'total_sales_amount'}, inplace=True)

# Round the total_sales_amount to 2 decimal places
transformed_df['total_sales_amount'] = transformed_df['total_sales_amount'].round(2)

# LOAD IT AGAIN (SAVE TRANSFORMED DATA)

cleaned = df.to_csv(r"C:\Users\LENOVO\OneDrive\المستندات\PYTHON\ASSIGNMENTS\Assignment_6_cleaned.csv", index=False)

# Re-checking the file for errors
# Check the files 
print("\n", df)

# View the info of the file 
print("\n", df.info())

# Check if there is any error
print(f"\nMissing Values:","\n", df.isnull().sum())

