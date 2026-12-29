from .db import get_connection
import pandas as pd

from .cleaning import clean_string_columns
from .extract import extract_purchase_chunks
def collect_dimension_records():
    chunks = extract_purchase_chunks(1000)
    supplier_counts = {}
    product_records = set()
    store_records = set()
    # Supplier
    for chunk in chunks:
        # Clean string columns
        chunk = clean_string_columns(chunk)
        # Identify VendorName and -Number by using chunk dictionary
        # 2-3 columns then use zip for each columns
        for vendor_number,vendor_name in zip(chunk["VendorNumber"],
                                             chunk["VendorName"]):
            if pd.notna(vendor_number) and pd.notna(vendor_name):
                # Create key (pair)
                supplier_key = (vendor_number,vendor_name)
                supplier_counts[supplier_key] = supplier_counts.get(supplier_key, 0) + 1
        # Product
        # more than 3 columns use tuple
        for product in chunk[["Brand","Description","Size","Classification"]].itertuples(index=False,name=None):
            product = tuple(
                None if pd.isna(value) else value
                for value in product
            )
            if any(value is not None for value in product):
                product_records.add(product)
        # Store
        store_records.update(chunk["Store"].dropna().unique())

    # Group names by supplier code
    best_suppliers = {}
    for pair,count in supplier_counts.items():
        number = pair[0]
        name = pair[1]
        if number not in best_suppliers:
            best_suppliers[number] = {}
        best_suppliers[number][name] = count

    # For each code, identify the name with the highest count and add it to the results list.
    supplier_records = []
    for number, names_dict in best_suppliers.items():
        best_name = max(names_dict, key=names_dict.get)
        supplier_records.append((best_name,number))

    # Convert product records and store records to list
    # Product records
    product_records = list(product_records)
    # Store records
    store_list = []
    for store in store_records:
        store_list.append((store,))
    return supplier_records, product_records, store_list

def insert_dimension_records(supplier_records, product_records, store_list):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        # Insert Suppliers
        supplier_sql = """
        INSERT INTO dim_supplier(vendor_name,vendor_number)
        VALUES (%s,%s);
        """
        cursor.executemany(supplier_sql,supplier_records)
        # Insert Products
        product_sql = """
        INSERT INTO dim_product(brand,description,size,classification)
        VALUES (%s,%s,%s,%s)
        """
        cursor.executemany(product_sql,product_records)
        # Insert Stores
        store_sql = """
        INSERT INTO dim_store(store_number)
        VALUES (%s)"""
        cursor.executemany(store_sql, store_list)

        connection.commit()
    except Exception as e:
        connection.rollback()
        print(f"Unexpected error while trying to insert data into MySQL: {e}")
        raise
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    
    suppliers, products, stores = collect_dimension_records()
    """
    print(f"Suppliers: {len(suppliers)} and result of the first 3 lines: {suppliers[:3]}")
    print(f"Products: {len(products)} and result of the first 3 lines: {products[:3]}")
    print(f"Stores: {len(stores)} and result of the first 3 lines: {stores[:3]}")
    """
    insert_dimension_records(suppliers,products,stores)