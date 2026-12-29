USE opspulse_db;

-- Create 4 curated tables (3 Dimensions and 1 Fact)

CREATE TABLE IF NOT EXISTS dim_supplier (
    supplier_key BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    vendor_name VARCHAR(255),
    vendor_number VARCHAR(50) UNIQUE
)  ENGINE=INNODB;

CREATE TABLE IF NOT EXISTS dim_product (
    product_key BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    brand VARCHAR(50),
    description TEXT,
    size VARCHAR(50),
    classification VARCHAR(50)
)  ENGINE=INNODB;

CREATE TABLE IF NOT EXISTS dim_store (
    store_key BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    store_number VARCHAR(50) UNIQUE
)  ENGINE=INNODB;

CREATE TABLE IF NOT EXISTS fact_purchase_detail (
    purchase_detail_key BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    source_row_id BIGINT UNSIGNED NOT NULL UNIQUE,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    supplier_key BIGINT UNSIGNED,
    product_key BIGINT UNSIGNED,
    store_key BIGINT UNSIGNED,
    PONumber VARCHAR(50),
    PODate DATE,
    ReceivingDate DATE,
    InvoiceDate DATE,
    PayDate DATE,
    PurchasePrice DECIMAL(12 , 2 ),
    Quantity INT,
    Dollars DECIMAL(12 , 2 ),
    InventoryID VARCHAR(50),
    -- Constraints for 3 foreign keys
    CONSTRAINT fk_dim_supplier FOREIGN KEY (supplier_key)
        REFERENCES dim_supplier (supplier_key),
    CONSTRAINT fk_dim_product FOREIGN KEY (product_key)
        REFERENCES dim_product (product_key),
    CONSTRAINT fk_dim_store FOREIGN KEY (store_key)
        REFERENCES dim_store (store_key)
)  ENGINE=INNODB;

SHOW TABLES;

SHOW CREATE TABLE fact_purchase_detail;

SELECT COUNT(*) FROM dim_supplier;
SELECT COUNT(*) FROM dim_product;
SELECT COUNT(*) FROM dim_store;

TRUNCATE fact_purchase_detail;
SELECT COUNT(*) FROM fact_purchase_detail;

SELECT
    COUNT(*) AS total_rows,
    MIN(source_row_id) AS min_source_row_id,
    MAX(source_row_id) AS max_source_row_id
FROM fact_purchase_detail;

SELECT *
FROM fact_purchase_detail
ORDER BY source_row_id
LIMIT 5;

DELETE FROM fact_purchase_detail;

SELECT source_row_id
FROM fact_purchase_detail
ORDER BY source_row_id
LIMIT 10;

-- Data Validation
SELECT COUNT(*) AS staging_rows
FROM stg_purchases;

SELECT COUNT(*) AS fact_rows
FROM fact_purchase_detail;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT source_row_id) AS unique_source_rows,
    MIN(source_row_id) AS min_source_id,
    MAX(source_row_id) AS max_source_id
FROM fact_purchase_detail;

SELECT
    SUM(supplier_key IS NULL) AS missing_supplier_key,
    SUM(product_key IS NULL) AS missing_product_key,
    SUM(store_key IS NULL) AS missing_store_key
FROM fact_purchase_detail;

SELECT
    f.source_row_id,
    s.vendor_number,
    s.vendor_name,
    p.brand,
    p.description,
    st.store_number,
    f.PONumber,
    f.Quantity,
    f.Dollars
FROM fact_purchase_detail f
LEFT JOIN dim_supplier s
    ON f.supplier_key = s.supplier_key
LEFT JOIN dim_product p
    ON f.product_key = p.product_key
LEFT JOIN dim_store st
    ON f.store_key = st.store_key
LIMIT 10;