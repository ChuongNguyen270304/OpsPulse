import pandas as pd
import pytest

from src.opspulse.load_facts import validate_fact_chunk

def create_valid_df():
    return pd.DataFrame({
        "source_row_id":[1,2,3],
        "supplier_key":[10,20,30],
        "product_key":[100,200,300],
        "store_key":[1000,2000,3000]
    })

# Test valid dataframe
def test_valid_fact_chunk():
    df = create_valid_df()
    assert validate_fact_chunk(df) is True

# Missing required columns
def test_missing_required_columns():
    df = create_valid_df()
    df = df.drop(columns=["supplier_key"])

    with pytest.raises(ValueError):
        validate_fact_chunk(df)

# Test NULL values
def test_null_values():
    df = create_valid_df()
    df.loc[0, "product_key"] = None

    with pytest.raises(ValueError):
        validate_fact_chunk(df)

# Duplicate values in source_row_id
def test_duplicate_source_row_id():
    df = create_valid_df()
    df.loc[1, "source_row_id"] = 1

    with pytest.raises(ValueError):
        validate_fact_chunk(df)
