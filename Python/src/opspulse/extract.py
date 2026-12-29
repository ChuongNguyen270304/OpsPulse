
import pandas as pd

from .db import get_connection

import mysql.connector

def extract_sample():
    connection = None
    cursor = None

    try:
        # Create MySQL connection
        connection = get_connection()

        # Create cursor
        cursor = connection.cursor()

        # Execute SQL query
        cursor.execute("""
            SELECT *
            FROM stg_purchases
            ORDER BY source_row_id
            LIMIT 1000
        """)

        # Fetch data
        rows = cursor.fetchall()
        columns = cursor.column_names

        # Create DataFrame
        df = pd.DataFrame(rows, columns=columns)

        # Display results
        '''
        print("Extracted", len(df), "rows successfully.")
        print("\nDataFrame preview:")
        print(df.head(10))

        print("\nDataFrame shape:", df.shape)
        '''
        return df
    
    except (mysql.connector.Error) as error:
        print(f"MySQL error: {error}")
    
    except Exception as error:
        print(f"Unexpected error: {error}")
        
    finally:
        # Close cursor
        if cursor is not None:
            cursor.close()

        # Close connection
        if connection is not None:
            connection.close()

def extract_purchase_chunks(chunk_size):
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
        SELECT *
        FROM stg_purchases
        ORDER BY source_row_id
        """)
        columns=cursor.column_names

        while True:
            rows=cursor.fetchmany(chunk_size)
            if not rows:
                break
            df = pd.DataFrame(rows,columns=columns)
            yield df
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()

if __name__ == "__main__":
    chunks = extract_purchase_chunks(chunk_size=1000)
    total_rows=0
    """
    for i in range(1,4):
            df_chunk = next(chunks,None)
            if df_chunk is None:
                print("No more data")
                break
            print(f"Chunk {i}: {len(df_chunk)} rows")
            print(f"Shape: {df_chunk.shape}\n")
            total_rows+=len(df_chunk)
    print(f"Total rows: {total_rows}")
    chunks.close()
    """

    total_rows = 0
    total_chunks = 0
    for chunk in extract_purchase_chunks(1000):
        total_rows+=len(chunk)
        total_chunks+=1

    print(f"Total rows: {total_rows}")
    print(f"Total chunks: {total_chunks}")