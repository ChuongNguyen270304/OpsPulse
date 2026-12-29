import pandas as pd
from decimal import Decimal
from .cleaning import *

from .extract import extract_sample

from pandas.api.types import is_datetime64_any_dtype
from pandas.testing import assert_frame_equal

def convert_numeric_columns(df):
    # Cleaned DataFrame from clean_numeric_columns
    clean_columns = clean_numeric_columns(df)
    # Convert PurchasePrice and Dollars to Decimal
    for column in ["PurchasePrice","Dollars"]:
        clean_columns[column] = clean_columns[column].map(lambda value: Decimal(str(value)) if pd.notna(value) else pd.NA)
    # Convert Quantity to Pandas Int64
    quantity = pd.to_numeric(clean_columns["Quantity"],errors="raise")
    decimal_quantity = (
    quantity.notna() & quantity.mod(1).ne(0))

    if decimal_quantity.any():
        raise ValueError("Quantity contains decimal values")
    # try to catch error values when quantity is not integer (for example: quantity = 5.5)
    clean_columns["Quantity"] = quantity.astype("Int64")
    
    return clean_columns

def convert_date_columns(df):
    # Reuse function cleaning for datetime
    clean_columns = clean_date_columns(df)
    date_columns = ["PODate",
                    "ReceivingDate",
                    "InvoiceDate",
                    "PayDate"]
    # Every value in each defined column will be converted to format datetime
    for column in date_columns:
        clean_columns[column] = pd.to_datetime(clean_columns[column],
                                               format="%Y-%m-%d",
                                               errors="raise")
    return clean_columns

def transform_purchases(df):
    df = convert_numeric_columns(df)
    df = convert_date_columns(df)
    return df

if __name__ == "__main__":
    # Test transform_purchases by extract sample with limit 1000
    df = extract_sample()
    original = df.copy(deep=True)
    trans = transform_purchases(df)

    # Row check between original and trans versions
    assert len(original) == len(trans)
    # Validate Data types of Quantity value and also PurchasePrice and Dollars
    assert trans["Quantity"].dtype == "Int64"

    for column in ["PurchasePrice","Dollars"]:
        assert trans[column].dropna().map(lambda value: isinstance(value,Decimal)).all()

    for column in ["PODate", "ReceivingDate", "InvoiceDate", "PayDate"]:
        assert is_datetime64_any_dtype(trans[column])

    # Identifier
    id_columns = [
        "InventoryId", "Store", "Brand",
        "VendorNumber", "PONumber"
    ]

    expected_id_columns = clean_string_columns(df)[id_columns]
    assert_frame_equal(trans[id_columns], expected_id_columns)

    # Original Dataframe
    assert_frame_equal(df, original)

    print("All transformation validations successfully passed!")