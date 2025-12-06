#this script shows the raw data set and cleans by fixing column names, removing invalid values, and dealing with missing data, and outputs a CSV ready for analysis.

import os
import re
import pandas as pd

#function to load the raw data sales from CSV file into a pandas dataframe
#This is copilot-assisted code it should read the file and return the dataframe
def load_raw_data(file_path):
    df = pd.read_csv(file_path)
    return df
#function to clean and standardize column names
#copilot-assisted code to rename columns to lowercase and replace spaces with underscores
def clean_column_names(df):
    # work on a copy to avoid side effects
    df = df.copy()
    df.columns = (
        df.columns
        .str.replace("_", "", regex=False)        # 1) remove ALL underscores
        .str.strip()                              # 2) trim spaces
        .str.lower()                              # 3) lower case
        .str.replace(r"\s+", "_", regex=True)     # 4) spaces → single underscore
        .str.replace("-", "_")                    # 5) hyphens → underscore
    )
    return df
#function to handle missing values in key numeric columns
#copilot-assisted code to fill missing values with the median of the column
def handle_missing_values(df, key_columns):
    for col in key_columns:
        if col in df.columns:
            median_value = df[col].median()
            df[col].fillna(median_value, inplace=True)
    return df
#function to remove rows with invalid numeric values
#copilot-assisted code to remove rows where key numeric columns have negative values
def remove_invalid_values(df, key_columns):
    for col in key_columns:
        if col in df.columns:
            df = df[df[col] >= 0]
    return df
if __name__ == "__main__":
    #define file paths for raw and cleaned data
    raw_path = "data/raw/sales_data.csv"
    cleaned_path = "data/cleaned/sales_data_cleaned.csv"

    #run the full cleaning pipeline
    df_raw = load_raw_data(raw_path)
    df_cleaned = clean_column_names(df_raw)
    df_cleaned = handle_missing_values(df_cleaned, key_columns=["sales_amount", "quantity_sold"])
    df_cleaned = remove_invalid_values(df_cleaned, key_columns=["sales_amount", "quantity_sold"])

    #save the cleaned data to a new CSV file
    df_cleaned.to_csv(cleaned_path, index=False)
    

    #quick preview in the terminal
    print("Cleaned Data Preview:")
    print(df_cleaned.head())
    print(df_cleaned.info())