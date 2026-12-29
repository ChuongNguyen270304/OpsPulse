USE opspulse_db;

-- Create Staging Tables

-- 1. Purchase Price Reference 2017
CREATE TABLE IF NOT EXISTS stg_purchase_prices_2017 (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT,
    brand VARCHAR(50),
    description TEXT,
    price VARCHAR(50),
    size VARCHAR(100),
    volume VARCHAR(50),
    classification VARCHAR(50),
    purchase_price VARCHAR(50),
    vendor_number VARCHAR(20),
    vendor_name VARCHAR(255),
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (source_row_id)
)  ENGINE=INNODB;

-- 2. Beginning Inventory
CREATE TABLE IF NOT EXISTS stg_beginning_inventory (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    InventoryID VARCHAR(50),
    Store VARCHAR(50),
    City VARCHAR(50),
    Brand VARCHAR(50),
    Description TEXT,
    Size VARCHAR(50),
    onHand VARCHAR(50),
    Price VARCHAR(50),
    startDate VARCHAR(50),
    PRIMARY KEY (source_row_id)
)  ENGINE=INNODB;
    
-- 3. Ending Inventory
CREATE TABLE IF NOT EXISTS stg_ending_inventory (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    InventoryId VARCHAR(100),
    Store VARCHAR(50),
    City VARCHAR(100),
    Brand VARCHAR(50),
    Description TEXT,
    Size VARCHAR(50),
    onHand VARCHAR(50),
    Price VARCHAR(50),
    endDate VARCHAR(50)
)  ENGINE=INNODB;

-- 4. Invoice Purchases
CREATE TABLE IF NOT EXISTS stg_invoice_purchases (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    VendorNumber VARCHAR(20),
    VendorName VARCHAR(255),
    InvoiceDate VARCHAR(50),
    PONumber VARCHAR(30),
    PODate VARCHAR(50),
    PayDate VARCHAR(50),
    Quantity VARCHAR(50),
    Dollars VARCHAR(50),
    Freight VARCHAR(50),
    Approval VARCHAR(50)
)  ENGINE=INNODB;

-- 5. Purchases
CREATE TABLE IF NOT EXISTS stg_purchases (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    InventoryId VARCHAR(100),
    Store VARCHAR(50),
    Brand VARCHAR(50),
    Description TEXT,
    Size VARCHAR(50),
    VendorNumber VARCHAR(20),
    VendorName VARCHAR(255),
    PONumber VARCHAR(30),
    PODate VARCHAR(50),
    ReceivingDate VARCHAR(50),
    InvoiceDate VARCHAR(50),
    PayDate VARCHAR(50),
    PurchasePrice VARCHAR(50),
    Quantity VARCHAR(50),
    Dollars VARCHAR(50),
    Classification VARCHAR(50),
    PRIMARY KEY (source_row_id)
)  ENGINE=INNODB;

-- 6. Sales
CREATE TABLE IF NOT EXISTS stg_sales (
    source_row_id BIGINT UNSIGNED AUTO_INCREMENT,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    InventoryId VARCHAR(100),
    Store VARCHAR(50),
    Brand VARCHAR(50),
    Description TEXT,
    Size VARCHAR(50),
    SalesQuantity VARCHAR(50),
    SalesDollars VARCHAR(50),
    SalesPrice VARCHAR(50),
    SalesDate VARCHAR(50),
    Volume VARCHAR(50),
    Classification VARCHAR(50),
    ExciseTax VARCHAR(50),
    VendorNo VARCHAR(20),
    VendorName VARCHAR(255),
    PRIMARY KEY (source_row_id)
)  ENGINE=INNODB;

-- Create etl_runs in database
USE opspulse_db;

CREATE TABLE IF NOT EXISTS etl_runs(
run_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
pipeline_name VARCHAR(100) NOT NULL,
started_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
finished_at DATETIME NULL,
status ENUM('RUNNING','SUCCESS','FAILED')
	NOT NULL DEFAULT 'RUNNING',
rows_processed BIGINT UNSIGNED NOT NULL DEFAULT 0,
chunks_processed INT UNSIGNED NOT NULL DEFAULT 0,
error_message TEXT NULL
)ENGINE=INNODB;

DESCRIBE etl_runs;

SELECT * 
FROM etl_runs
ORDER BY run_id DESC
LIMIT 5;

TRUNCATE etl_runs;

SELECT *
FROM etl_runs;
-- 7. Verify Database and Tables
SELECT DATABASE();
USE opspulse_db;

SHOW TABLES;

DESCRIBE stg_purchase_prices_2017;
DESCRIBE stg_beginning_inventory;
DESCRIBE stg_ending_inventory;
DESCRIBE stg_invoice_purchases;
DESCRIBE stg_purchases;
DESCRIBE stg_sales;

-- Checking if mySQL could access to my computer files

SHOW GLOBAL VARIABLES LIKE 'local_infile';
SET GLOBAL local_infile = ON;

-- =====================================================
-- IMPORT 6 CSV FILES INTO MYSQL
-- =====================================================

-- Example:
-- id,full_name,bio
-- 1,"Nguyễn Văn A","Thích đọc sách, nghe nhạc"
-- 2,"Trần Thị ""Bống"" B",Sống tại Hà Nội


USE opspulse_db;

-- -----------------------------------------------------
-- CLEAR STAGING TABLES BEFORE FULL RELOAD
-- -----------------------------------------------------

TRUNCATE TABLE stg_purchase_prices_2017;
TRUNCATE TABLE stg_beginning_inventory;
TRUNCATE TABLE stg_ending_inventory;
TRUNCATE TABLE stg_invoice_purchases;
TRUNCATE TABLE stg_purchases;
TRUNCATE TABLE stg_sales;

-- -----------------------------------------------------
-- IMPORT PURCHASE PRICE REFERENCE
-- File: 2017PurchasePricesDec.csv
-- Expected rows: 12,261
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/2017PurchasePricesDec.csv'
INTO TABLE stg_purchase_prices_2017

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY 0x0D0A

IGNORE 1 LINES

(
    brand,
    description,
    price,
    size,
    volume,
    classification,
    purchase_price,
    vendor_number,
    vendor_name
);

SHOW WARNINGS;

SELECT *
FROM stg_purchase_prices_2017
LIMIT 5;

-- -----------------------------------------------------
-- IMPORT BEGINNING INVENTORY
-- File: BegInvFINAL12312016.csv
-- Expected rows: 206,529
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/BegInvFINAL12312016.csv'

INTO TABLE stg_beginning_inventory

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 LINES

(
    InventoryId,
    Store,
    City,
    Brand,
    Description,
    Size,
    onHand,
    Price,
    startDate
);

SHOW WARNINGS;

SELECT *
FROM stg_beginning_inventory
LIMIT 5;


-- -----------------------------------------------------
-- IMPORT ENDING INVENTORY
-- File: EndInvFINAL12312016.csv
-- Expected rows: 224,489
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/EndInvFINAL12312016.csv'

INTO TABLE stg_ending_inventory

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 LINES

(
    InventoryId,
    Store,
    City,
    Brand,
    Description,
    Size,
    onHand,
    Price,
    endDate
);

SHOW WARNINGS;

-- -----------------------------------------------------
-- IMPORT INVOICE PURCHASES
-- File: InvoicePurchases12312016.csv
-- Expected rows: 5,543
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/InvoicePurchases12312016.csv'

INTO TABLE stg_invoice_purchases

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 LINES

(
    VendorNumber,
    VendorName,
    InvoiceDate,
    PONumber,
    PODate,
    PayDate,
    Quantity,
    Dollars,
    Freight,
    Approval
);

SHOW WARNINGS;


-- -----------------------------------------------------
-- IMPORT PURCHASES
-- File: PurchasesFINAL12312016.csv
-- Expected rows: 2,372,474
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/PurchasesFINAL12312016.csv'

INTO TABLE stg_purchases

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 LINES

(
    InventoryId,
    Store,
    Brand,
    Description,
    Size,
    VendorNumber,
    VendorName,
    PONumber,
    PODate,
    ReceivingDate,
    InvoiceDate,
    PayDate,
    PurchasePrice,
    Quantity,
    Dollars,
    Classification
);

SHOW WARNINGS;
SELECT *
FROM stg_purchases
LIMIT 5;


-- -----------------------------------------------------
-- IMPORT SALES
-- File: SalesFINAL12312016.csv
-- Expected rows: 1,048,575
-- -----------------------------------------------------

LOAD DATA LOCAL INFILE
'C:/OpsPulseData/SalesFINAL12312016.csv'

INTO TABLE stg_sales

CHARACTER SET utf8mb4

FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'

LINES TERMINATED BY '\r\n'

IGNORE 1 LINES

(
    InventoryId,
    Store,
    Brand,
    Description,
    Size,
    SalesQuantity,
    SalesDollars,
    SalesPrice,
    SalesDate,
    Volume,
    Classification,
    ExciseTax,
    VendorNo,
    VendorName
);

SHOW WARNINGS;
