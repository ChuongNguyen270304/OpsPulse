from src.opspulse.db import get_connection
from src.opspulse.extract import extract_sample
from src.opspulse.load_facts import (
    get_dimension_lookups,
    prepare_fact_chunk,
    insert_fact_chunk
)

def main():
    # Prepare 3 samples
    df = extract_sample().head(3)

    supplier_lookup, product_lookup, store_lookup = get_dimension_lookups()

    prepared_df = prepare_fact_chunk(df,supplier_lookup,product_lookup, store_lookup)

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # First Insert
        insert_fact_chunk(cursor, prepared_df)
        connection.commit()

        cursor.execute("""
        SELECT COUNT(*) FROM fact_purchase_detail_test
        """)
        first_count = cursor.fetchone()[0]
        print(f"Rows after FIRST insert: {first_count}")

        # Second Insert
        insert_fact_chunk(cursor, prepared_df)
        connection.commit()

        cursor.execute("""
        SELECT COUNT(*),
        COUNT(DISTINCT source_row_id)
        FROM fact_purchase_detail_test
        """)

        total_rows, unique_rows = cursor.fetchone()

        print("Rows after second INSERT:", total_rows)
        print("Unique source_row_ids:", unique_rows)

        assert first_count == 3
        assert total_rows == 3
        assert unique_rows == 3

        print("Upsert test passed!")
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    main()