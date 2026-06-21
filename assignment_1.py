import pandas as pd

#step1:load the dataset using pandas
df = pd.read_csv("./combined_dataset.csv")
print(df)

#step2:Explore data (head/tail, shape, columns, data types)
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print(f"\nDataset shape: {df.shape}")

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

#step3:Handle missing values (identify, fill/drop)
print("\nMissing values per column:")
print(df.isnull().sum())


df_dropped = df.dropna()
print("\nShape after dropping missing rows:", df_dropped.shape)


df_filled = df.fillna(df.mean(numeric_only=True))
print("\nShape after filling missing values:", df_filled.shape)

#step4:Perform basic operations (filter rows, select columns)

print("\nSelect a single column 'product_id':")
print(df['product_id'].head())

print("\nSelect columns ['title', 'rating']:")
print(df[['title', 'rating']].head())

print("\nFilter rows where 'product_id' > 10000000:")
filtered = df[df['product_id'] > 10000000]
print(filtered.head())

#step5:Remove duplicates

num_dupes = df.duplicated().sum()
print(f"Total duplicate rows (all columns): {num_dupes}")

df_no_dupes = df.drop_duplicates(keep='first')
print("\nShape after drop_duplicates (keep='first'):", df_no_dupes.shape)

#step6:Create derived column (total_amount = price * quantity)

if 'price' in df.columns and 'quantity' in df.columns:
    df['price'] = pd.to_numeric(df['price'])
    df['quantity'] = pd.to_numeric(df['quantity'])
    df['total_amount'] = df['price'] * df['quantity']
    print("Added 'total_amount' to df. Sample values:")
    print(df[['price', 'quantity', 'total_amount']].head())
else:
    print("Columns 'price' and/or 'quantity' not found in df. Available columns:")
    print(df.columns.tolist())

#step7:Save the cleaned dataset as a new CSV file

cleaned_file = './combined_dataset_cleaned.csv'
output_df = df_no_dupes.copy()
output_df.to_csv(cleaned_file, index=False)
print(f"\nSaved cleaned dataset to: {cleaned_file}")



