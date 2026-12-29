from .extract import *
from .cleaning import clean_string_columns
from .db import get_connection
from .transform import transform_purchases

import pandas as pd

def get_dimension_lookups():
    connection = get_connection()
    cursor = connection.cursor()
    try:
        # Supplier lookup
        cursor.execute("""
        SELECT vendor_number, supplier_key
        FROM dim_supplier;
        """)
        supplier_lookup = {row[0]:row[1] for row in cursor.fetchall()}
        # Product lookup
        cursor.execute("""
        SELECT brand,description,size,classification,product_key
        FROM dim_product;
        """)
        product_lookup = {row[:4]:row[4] for row in cursor.fetchall()}
        # Store lookup
        cursor.execute("""
        SELECT store_number,store_key
        FROM dim_store;
        """)
        store_lookup = {row[0]:row[1] for row in cursor.fetchall()}
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        cursor.close()
        connection.close()
    return supplier_lookup, product_lookup, store_lookup

def start_etl_run(cursor, pipeline_name):
    cursor.execute("""
    INSERT INTO etl_runs(pipeline_name,status)
    VALUES (%s,'RUNNING')
    """,(pipeline_name,))

    return cursor.lastrowid

def finish_etl_run(cursor,
                    run_id,
                    status,
                    rows_processed,
                    chunks_processed,
                    error_message=None,
                    ):
    cursor.execute("""
    UPDATE etl_runs
    SET finished_at = NOW(),
        status = %s,
        rows_processed = %s,
        chunks_processed = %s,
        error_message = %s
    WHERE run_id = %s
    """,(status,rows_processed,chunks_processed,error_message,run_id))

def map_surrogate_keys(df, supplier_lookup, product_lookup, store_lookup):
    # Supplier mapping
    df["supplier_key"] = df["VendorNumber"].map(supplier_lookup)
    # Store mapping
    df["store_key"] = df["Store"].map(store_lookup)
    # Product mapping
    product_columns = ["Brand","Description","Size","Classification"]
    product_tuples = df[product_columns].apply(
        lambda row: tuple(None if pd.isna(value) else value for value in row),axis=1)
    df["product_key"] = [product_lookup.get(t) for t in product_tuples]
    return df

def prepare_fact_chunk(df, supplier_lookup, product_lookup, store_lookup):
    df = clean_string_columns(df)
    df = transform_purchases(df)
    df = map_surrogate_keys(df, supplier_lookup, product_lookup, store_lookup)
    return df

def insert_fact_chunk(cursor,prepared_df):
        # Insert fact chunk
        fact_sql = """
        INSERT INTO fact_purchase_detail_test(source_row_id,supplier_key,product_key,
        store_key,PONumber,PODate,ReceivingDate,InvoiceDate,PayDate,PurchasePrice,Quantity,Dollars,
        InventoryID)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) AS incoming
        ON DUPLICATE KEY UPDATE
        supplier_key = incoming.supplier_key,
        product_key = incoming.product_key,
        store_key = incoming.store_key,
        PONumber = incoming.PONumber,
        PODate = incoming.PODate,
        ReceivingDate = incoming.ReceivingDate,
        InvoiceDate = incoming.InvoiceDate,
        PayDate = incoming.PayDate,
        PurchasePrice = incoming.PurchasePrice,
        Quantity = incoming.Quantity,
        Dollars = incoming.Dollars,
        InventoryID = incoming.InventoryID"""


        columns = [
        "source_row_id", "supplier_key", "product_key", "store_key",
        "PONumber", "PODate", "ReceivingDate", "InvoiceDate", "PayDate",
        "PurchasePrice", "Quantity", "Dollars", "InventoryId"]
        records_df = prepared_df[columns].astype(object)
        records = records_df.apply(lambda row: tuple(None if pd.isna(value) else value for value in row), axis=1)
        cursor.executemany(fact_sql, records.tolist())

        """
        records_df = prepared_df[columns].astype(object)
        records_df = records_df.where(pd.notna(records_df), None)
        records = list(records_df.itertuples(index=False, name=None))
        """
def run_purchase_etl():
    connection = get_connection()
    cursor = connection.cursor()
    
    chunks = None
    run_id = None
    
    total_chunks = 0
    total_rows = 0
    
    try:
        # Start ETL Logging
        run_id = start_etl_run(cursor, "purchases_to_curated")
        connection.commit()
    
        # Get dimension lookups
        supplier_lookup, product_lookup, store_lookup = get_dimension_lookups()
    
        # Extract chunks
        chunks = extract_purchase_chunks(1000)
    
        for chunk in chunks:
            prepared_df = prepare_fact_chunk(
                chunk,
                supplier_lookup,
                product_lookup,
                store_lookup
            )
            validate_fact_chunk(prepared_df)

            insert_fact_chunk(cursor, prepared_df)
            total_rows += len(prepared_df)
            total_chunks += 1
    
            # Update ETL progress
            cursor.execute("""
                UPDATE etl_runs
                SET rows_processed = %s,
                    chunks_processed = %s
                WHERE run_id = %s
            """, (total_rows, total_chunks, run_id))
    
            connection.commit()
    
            if total_chunks % 100 == 0:
                print(f"Loaded {total_rows:,} rows")
    
        # Finish ETL Logging
        finish_etl_run(
            cursor, run_id, "SUCCESS",
            total_rows, total_chunks
        )
        connection.commit()
    
        print(f"Total rows loaded: {total_rows:,}")
        print(f"Total chunks: {total_chunks:,}")
        print("ETL completed successfully!")
    
    except Exception as e:
        connection.rollback()
    
        if run_id is not None:
            try:
                finish_etl_run(
                    cursor, run_id, "FAILED",
                    total_rows, total_chunks, str(e)
                )
                connection.commit()
    
            except Exception as log_error:
                connection.rollback()
                print(f"Could not update ETL log: {log_error}")
    
        raise
    
    finally:
        if chunks is not None:
            chunks.close()
    
        cursor.close()
        connection.close()
def validate_fact_chunk(df):
    required_columns = [
        "source_row_id",
        "supplier_key",
        "product_key",
        "store_key"
    ]
    # Required column exists
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    # Required column cannot contains null
    for column in required_columns:
        if df[column].isna().any():
            raise ValueError(f"{column} contains NULL values")

    # Source_row_id cannot duplicated:
    if df["source_row_id"].duplicated().any():
        raise ValueError(f"Duplicate source_row_id detected")
    return True
if __name__ == "__main__":
    """
    print(len(supplier_lookup))
    print(len(product_lookup))
    print(len(store_lookup))
    
    
    df = clean_string_columns(df)

    mapped_df = map_surrogate_keys(df, supplier_lookup, product_lookup, store_lookup)

    print(mapped_df[
        ["supplier_key","product_key","store_key"]
         ].head(5))
    print(mapped_df[
          ["supplier_key","product_key","store_key"]
          ].isna().sum())
    
    df = extract_sample()
    supplier_lookup, product_lookup, store_lookup = get_dimension_lookups()

    prepared_df = prepare_fact_chunk(df, supplier_lookup, product_lookup, store_lookup)

    print("Rows:", len(prepared_df))

    print(prepared_df[
    ["source_row_id", "supplier_key", "product_key", "store_key"]
    ].head(5))

    print(prepared_df[
    ["supplier_key", "product_key", "store_key"]
    ].isna().sum())

    print(prepared_df.dtypes)
    """
    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Test 1: Start ETL Run
        run_id = start_etl_run(
            cursor,
            "opspulse_logging_test"
        )
        connection.commit()

        print("RUNNING created:", run_id)

        # Test 2: Finish ETL Run
        finish_etl_run(
            cursor,
            run_id,
            "SUCCESS",
            0,
            0
        )
        connection.commit()

        print("SUCCESS updated!")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()