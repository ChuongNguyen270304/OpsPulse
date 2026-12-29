-- =====================================================
-- VERIFY IMPORTED ROW COUNTS
-- =====================================================
USE opspulse_db;

SELECT 
    'stg_purchase_prices_2017' AS table_name,
    COUNT(*) AS rows_loaded
FROM
    stg_purchase_prices_2017 
UNION ALL SELECT 
    'stg_beginning_inventory', COUNT(*)
FROM
    stg_beginning_inventory 
UNION ALL SELECT 
    'stg_ending_inventory', COUNT(*)
FROM
    stg_ending_inventory 
UNION ALL SELECT 
    'stg_invoice_purchases', COUNT(*)
FROM
    stg_invoice_purchases 
UNION ALL SELECT 
    'stg_purchases', COUNT(*)
FROM
    stg_purchases 
UNION ALL SELECT 
    'stg_sales', COUNT(*)
FROM
    stg_sales
ORDER BY table_name;

USE opspulse_db;

-- 1. List all tables
SHOW TABLES;

SHOW CREATE TABLE stg_purchase_prices_2017;

SHOW CREATE TABLE stg_beginning_inventory;

SHOW CREATE TABLE stg_ending_inventory;

SHOW CREATE TABLE stg_invoice_purchases;

SHOW CREATE TABLE stg_purchases;

SHOW CREATE TABLE stg_sales;

SELECT COUNT(*) AS total_rows;

SELECT 
    *
FROM
    stg_purchases
ORDER BY source_row_id
LIMIT 5;

-- Check source_row_id with count(*)
SELECT 
    COUNT(*) AS rows_loaded,
    COUNT(DISTINCT source_row_id) AS distinct_source_row_ids
FROM
    stg_purchases;

-- Check how many vendor_names for each vendor_number
SELECT 
    VendorNumber,
    COUNT(DISTINCT VendorName) AS vendor_name_variants
FROM
    stg_purchases
GROUP BY VendorNumber
HAVING vendor_name_variants > 1
LIMIT 20;

-- Check if each InventoryID inquire only unique Store, Brand, Description and Size
SELECT 
    InventoryId,
    COUNT(DISTINCT Store) AS store_variants,
    COUNT(DISTINCT Brand) AS brand_variants,
    COUNT(DISTINCT Description) AS description_variants,
    COUNT(DISTINCT Size) AS size_variants
FROM
    stg_purchases
GROUP BY InventoryId
HAVING store_variants > 1 OR brand_variants > 1
    OR description_variants > 1
    OR size_variants > 1
LIMIT 20;

-- Check if each PONumber has more than 1 VendorNumbers
SELECT PONumber,
COUNT(DISTINCT VendorNumber) AS supplier_count
FROM stg_purchases
GROUP BY PONumber
HAVING supplier_count > 1;

-- Identify actual names of VendorNumber and to show the numbers it repeated
SELECT VendorNumber,
VendorName,
COUNT(*) as rows_count
FROM stg_purchases
WHERE VendorNumber IN ('1587','2000','4425')
GROUP BY VendorNumber, VendorName
ORDER BY VendorNumber, rows_count DESC;

SHOW CREATE TABLE stg_purchases;