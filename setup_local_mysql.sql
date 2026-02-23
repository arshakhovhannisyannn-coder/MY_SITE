-- Setup script for local MySQL
-- Run this in your local MySQL to prepare the database

CREATE DATABASE IF NOT EXISTS event_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Grant permissions (adjust username as needed)
-- GRANT ALL PRIVILEGES ON event_management.* TO 'root'@'%';
-- FLUSH PRIVILEGES;

-- Show databases to confirm
SHOW DATABASES;
