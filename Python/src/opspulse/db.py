import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT/".env")

def get_connection():
    """Create a connection to the OpsPulse MySQL database."""

    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=int(os.getenv("DB_PORT","3306")),
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connection_timeout = 10
    )

def main():
    connection = None
    cursor = None
    
    try:
        # Connect to MySQL
        connection = get_connection()
        
        # Execute a test query
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE(), VERSION()")
        
        database,version = cursor.fetchone()
        
        print(f"Connected database: {database}")
        print(f"MySQL Version: {version}")
        
    except (mysql.connector.Error, KeyError, ValueError) as error:
        print(f"Connected failed: {error}")
    
    finally:
        if cursor is not None:
            cursor.close()
        
        if connection is not None and connection.is_connected():
            connection.close()
            print("Connection closed.")
    
if __name__ == "__main__":
    main()