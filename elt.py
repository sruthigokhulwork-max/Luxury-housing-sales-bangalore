
# LUXURY HOUSING - DATA CLEANING/ ETL PROCESS


import pandas as pd
import numpy as np
import os

# STEP 1: LOAD THE DATA 

BASE_DIR = os.getcwd()
RAW_DATA = os.path.join(BASE_DIR, "Luxury_Housing_Bangalore.csv")

# pd.read_csv reads the CSV file into a DataFrame (like a table in Python)
df = pd.read_csv(RAW_DATA)
# print(df)

print("total Rows and Columns")
print(f"   Total Rows    : {df.shape[0]}")
print(f"   Total Columns : {df.shape[1]}")

# STEP 2: SEE THE COLUMNS

print("\n Column Names:")
for col in df.columns:
    print(f"   {col}")

# STEP 3: CHECK MISSING VALUES 

print("\n Missing Values per Column:")
print(df.isnull().sum())

# STEP 4: SEE DATA TYPES 

print("\n Data Types:")
print(df.dtypes)


# STEP 5 : DATA CLEANING

# 5.1 cleaning the ticket price- its a str(having ₹, spaces and "cr" ), we need to convert it into a float.

# Let's see the RAW values before cleaning

print("Raw Ticket_Price_Cr samples:")
print(df['Ticket_Price_Cr'].head(10).tolist())


def clean_price(value):
    if pd.isnull(value):
        return np.nan
    value = str(value).replace('₹', '').replace('Cr', '').replace('cr', '').replace(',', '').strip()
    try:
        return float(value)
    except:
        return np.nan

df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].apply(clean_price)
df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].fillna(df['Ticket_Price_Cr'].median())
print("Ticket_Price_Cr cleaned. Sample:", df['Ticket_Price_Cr'].head(10).tolist())

#  5.2 Adding the missing values and removing the negative values

print(df[['Unit_Size_Sqft', 'Ticket_Price_Cr', 'Amenity_Score']].dtypes)

# This is done to check how many negative values exist

# # We convert the columns to numeric, coercing errors to NaN (which will be counted as missing values)
df['Ticket_Price_Cr'] = pd.to_numeric(df['Ticket_Price_Cr'], errors='coerce')
df['Unit_Size_Sqft'] = pd.to_numeric(df['Unit_Size_Sqft'], errors='coerce')
df['Amenity_Score'] = pd.to_numeric(df['Amenity_Score'], errors='coerce')

# # Checking and printing the negatives
neg_price = (df['Ticket_Price_Cr'] < 0).sum()
neg_size = (df['Unit_Size_Sqft'] < 0).sum()
neg_amenity = (df['Amenity_Score'] < 0).sum()


print(f"Negative Ticket_Price_Cr : {neg_price}")
print(f"Negative Unit_Size_Sqft  : {neg_size}")
print(f"Negative Amenity_Score   : {neg_amenity}")


# # Replacing the negatives with NaN first, then with median (since price and size can never be negative in real life
# # loc = locating the rows having negatives and replacing the values with NaN, then filling the NaNs with median

df.loc[df['Ticket_Price_Cr'] < 0, 'Ticket_Price_Cr'] = np.nan
df.loc[df['Unit_Size_Sqft'] < 0, 'Unit_Size_Sqft']   = np.nan
df.loc[df['Amenity_Score'] < 0, 'Amenity_Score']   = np.nan
df['Ticket_Price_Cr'] = df['Ticket_Price_Cr'].fillna(df['Ticket_Price_Cr'].median())
df['Unit_Size_Sqft']  = df['Unit_Size_Sqft'].fillna(df['Unit_Size_Sqft'].median())
df['Amenity_Score'] = df['Amenity_Score'].fillna(df['Amenity_Score'].median())

print(df[['Unit_Size_Sqft','Ticket_Price_Cr','Amenity_Score']].head())

# Filling text with placeholders

Buyer_Comments = df['Buyer_Comments']
print(df['Buyer_Comments'].head())
df['Buyer_Comments'] = df['Buyer_Comments'].fillna("No Comments")
print(df['Buyer_Comments'])

# 5.3 Normalize the text columns

#  the column names are not nolrmalized eg:some are like Sarjapur, some are like HENNUR ROAD, some are like mg road 
#    so we create a common text code like Sarjapur, Hennur Road, Mg Road

text_columns = ['Micro_Market', 'Developer_Name', 'Configuration',
                'Possession_Status', 'Sales_Channel', 'Buyer_Type']

# print(df[text_columns].dtypes)

for col in text_columns:
    df[col] = df[col].str.strip().str.title()

# print(df[text_columns])

# 5.4  Creating New Columns

#  the new columns are created from the existing columns so that the buyers can have 
# deep analysis in the area they are planning to buy.

# 5.4.a Price per Square Foot
#                   Formula: Ticket_Price_Cr * 10,000,000 (1 Cr = 1,00,00,000) / sqft
# To find the cost of a single square foot, we divide the ticket_price_Cr with the unit_Size_Sqft

df['Price_per_Sqft'] = (
    (df['Ticket_Price_Cr'].astype('float32') * 10000000) /
     df['Unit_Size_Sqft'].astype('float32')
).round(2)
df['Price_per_Sqft'] = df['Price_per_Sqft'].round(2)

# print(df['Price_per_Sqft'])
print(df.head())


# 5.4.b Possession Status
# Here, we convert the possessed(ready to move) into 1 and not possessed(under construction, launched) into 0, so that we can do 
# some analysis on the possession status of the properties.

df['Possession_Status'] = df['Possession_Status'].apply(lambda x: 1 if str(x).strip().lower() == 'ready to move' else 0)
print(df['Possession_Status'].head(25))

# 5.4.c Transaction type
# here, we convert the transaction type(primary, secondary) into booking flag,this helps us by giving detailed insights about the
# house we are buying.

# primary = Buying DIRECTLY from the builder/developer(new property)
# secondary = Buying from an existing owner (resale property)

df['Booking_Flag'] = df['Transaction_Type'].apply(lambda x: 1 if str(x).strip().lower() == 'primary' else 0)
print(df['Booking_Flag'].head(25))

# 5.4.d Quarter_Number
# here, we can have quarters as "actual numbers", this helps us in sorting the data from the start and the end of the year, 
# helps in grouping the data based on quarters and also we can calculate how many months have been passed.

df['Purchase_Quarter'] = pd.to_datetime(df['Purchase_Quarter'])
df['Quarter_Number'] = df['Purchase_Quarter'].dt.quarter
df['Year'] = df['Purchase_Quarter'].dt.year
df['Quarter_Label'] = 'Q' + df['Quarter_Number'].astype(str) + '-' + df['Year'].astype(str)
print(df[['Purchase_Quarter', 'Quarter_Number', 'Year', 'Quarter_Label']].head(10))

# 5.5 Removing the duplicates
#  Sometimes the same property will be listed twice.So we remove the duplicate rows 

before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"Removed {before - after} duplicate rows. Remaining rows: {after}")
print(df.head())


# 6. Exporting the cleaned data

CLEANED_PATH = os.path.join(BASE_DIR, "Luxury_Housing_Cleaned.csv")
df.to_csv(CLEANED_PATH, index=False)

# 7. Verifying the cleaned data(finding the missing values)

missing = df.isnull().sum()
missing = missing[missing > 0]
if len(missing) == 0:
    print("  Zero missing values")
else:
    print("   Still missing:", missing)

print(f"Final shape: {df.shape[0]} rows, {df.shape[1]} columns")


