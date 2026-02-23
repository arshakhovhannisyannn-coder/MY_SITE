-- Reset Database Script
-- Run this in your MySQL to clean up and recreate the database

-- Drop the existing database (WARNING: This will delete all data!)
DROP DATABASE IF EXISTS event_management;

-- Create a fresh database
CREATE DATABASE event_management
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- Verify the database was created
SHOW DATABASES LIKE 'event_management';

-- Select the database
USE event_management;

-- Show that it's empty
SHOW TABLES;

-- Success message
SELECT 'Database reset successfully! Now restart the backend container.' AS message;
