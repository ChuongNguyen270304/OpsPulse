
from .extract import extract_sample

def profile_dataframe(df):
    print(f"Extracted {len(df)} rows successfully.")

    print("\nDataFrame preview:")
    print(df.head(10))

    print(f"\nShape:\n{df.shape}")
    print(f"\nData types:\n{df.dtypes}")
    print(f"\nMissing values:\n{df.isna().sum()}")
    print(f"\nEmpty values:\n{df.eq('').sum()}")

    return df

if __name__ == "__main__":
    df = extract_sample()

    if df is not None:
        columns_to_inspect = [
            "InventoryId",
            "PurchasePrice",
            "Quantity",
            "Dollars",
            "VendorNumber",
            "PONumber",
            "PODate",
            "ReceivingDate",
            "InvoiceDate",
            "PayDate"
        ]
        print("\nPurchase data inspection:")
        print(
            df[columns_to_inspect]
            .head(5)
            .to_string(index=False, line_width=1000)
        )

    