import pandas as pd
from .extract import extract_sample

def clean_string_columns(df):
    # Make a copy of DataFrame
    df_copy = df.copy()
    # Select columns with string or object data types
    str_columns=df_copy.select_dtypes(include=["string","object"]).columns.tolist()
    # In each column from columns the data will be stripped and when the value is "" it will be replaced with NA
    for column in str_columns:
        df_copy[column] = df_copy[column].map(lambda value: ( value.strip() if isinstance(value,str) else value))
        df_copy[column] = df_copy[column].replace("",pd.NA)
    # Return the cleaned DataFrame.
    return df_copy

def clean_numeric_columns(df):
    df_clean = clean_string_columns(df)
    numeric_columns = ["PurchasePrice","Quantity","Dollars"]
    for column in numeric_columns:
        converted = pd.to_numeric(df_clean[column],errors="coerce")
        invalid = (converted.isna() & df_clean[column].notna())

        if invalid.any():
            raise ValueError(f"Invalid values in {column}"
                             f"{df_clean.loc[invalid, column].head(5).tolist()}")
    return df_clean
def clean_date_columns(df):
    df_clean = clean_string_columns(df)
    date_columns = ["PODate","ReceivingDate","InvoiceDate","PayDate"]
    for column in date_columns:
        date_values = pd.to_datetime(df_clean[column],format="%Y-%m-%d",errors="coerce")
        invalid = (date_values.isna() & df_clean[column].notna())

        if invalid.any():
            raise ValueError(f"Invalid values in {column}"
                             f"{df_clean.loc[invalid, column].head(5).tolist()}")
    return df_clean
def inspect_numeric_columns(df):
    # Columns to inspect
    df_numerics = df[["PurchasePrice", "Quantity","Dollars"]]
    # Total from missing values
    print(f"Total missing values: {df_numerics.isna().sum()}")
    # Total from empty values
    print(f"\nTotal empty values: {df_numerics.eq("").sum()}")
    # Temporary conversion to numeric values for profiling
    d = df_numerics.apply(pd.to_numeric,errors="coerce")
    quantity = d["Quantity"]
    decimal_quantity_count = (quantity.notna() & quantity.mod(1).ne(0)).sum()
    print(f"\nDecimal quantities: {decimal_quantity_count}")
    # Invalid values
    invalid_values = (d.isna() & df_numerics.notna() & df_numerics.ne("")).sum()
    print(f"\nInvalid values: {invalid_values}")
    print(f"\nMinimum value: {d.min()} \nMaximum value: {d.max()}")
    print(f"\nNegative values: {d.lt(0).sum()} \nZero values: {d.eq(0).sum()}")

def inspect_date_columns(df):
    df_date = df[["PODate","ReceivingDate","InvoiceDate","PayDate"]]
    # Total from missing values
    print(f"Total missing values: {df_date.isna().sum()}")
    # Total from empty values
    print(f"\nTotal empty values: {df_date.eq("").sum()}")
    # Temporary conversion to date values for profiling
    d = df_date.apply(pd.to_datetime,format="%Y-%m-%d",errors="coerce")
    invalid_dates = (d.isna() & df_date.notna() & df_date.ne("")).sum()
    print(f"\nInvalid dates: {invalid_dates}")
    print(f"\nMinimum date: {d.min()} \n Maximum date: {d.max()}")
if __name__ == "__main__":
    df = extract_sample()
    cleaned_df = clean_string_columns(df)
    '''
    inspect_numeric_columns(df)
    print(cleaned_df.head(5))
    '''
    inspect_date_columns(df)
    