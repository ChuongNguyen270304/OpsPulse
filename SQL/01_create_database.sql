-- =========================================
-- OpsPulse: Database & Raw Staging Layer
-- Task 2
-- =========================================

-- Create Database
CREATE DATABASE IF NOT EXISTS opspulse_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_0900_ai_ci;

USE opspulse_db;

SELECT DATABASE(), VERSION();

SELECT *
FROM stg_purchases
LIMIT 10;