-- =====================================================
-- Student Record Management System
-- Database setup, default admin, and dummy student data
-- =====================================================

CREATE DATABASE IF NOT EXISTS student_record_system
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE student_record_system;

-- Admin accounts
CREATE TABLE IF NOT EXISTS admins (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_admins_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Student records
CREATE TABLE IF NOT EXISTS students (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    name VARCHAR(20) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    email VARCHAR(50) NOT NULL,
    state VARCHAR(50) NOT NULL,
    gender ENUM('Male', 'Female') NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_students_name (name),
    KEY idx_students_gender (gender)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Default admin account: admin / Admin@123
-- The stored value is a password_hash() hash, not the plain-text password.
INSERT IGNORE INTO admins (username, password_hash)
VALUES ('admin', '$2y$10$zgiQD9OzXs1QLjR20JXckusDW.XQZpdcXaPegmfKez0DvXfdBReNy');

-- Dummy records for manual demonstration and automation testing.
-- Each unique email is used as the idempotency key.
INSERT INTO students (name, phone, email, state, gender)
SELECT 'Aisha Rahman', '+60 12-345 6789', 'aisha.rahman@example.com', 'Johor', 'Female'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'aisha.rahman@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Daniel Lim', '+60 16-234 5678', 'daniel.lim@example.com', 'Kedah', 'Male'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'daniel.lim@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Nur Izzati', '+60 17-456 7890', 'nur.izzati@example.com', 'Kelantan', 'Female'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'nur.izzati@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Ethan Tan', '+60 11-2678 9012', 'ethan.tan@example.com', 'Melaka', 'Male'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'ethan.tan@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Siti Aminah', '+60 13-567 8901', 'siti.aminah@example.com', 'Pahang', 'Female'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'siti.aminah@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Marcus Wong', '+60 14-678 9012', 'marcus.wong@example.com', 'Penang', 'Male'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'marcus.wong@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Priya Nair', '+60 18-789 0123', 'priya.nair@example.com', 'Perak', 'Female'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'priya.nair@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Farid Ismail', '+60 19-890 1234', 'farid.ismail@example.com', 'Sabah', 'Male'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'farid.ismail@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Chloe Lee', '+60 10-9012 3456', 'chloe.lee@example.com', 'Sarawak', 'Female'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'chloe.lee@example.com');

INSERT INTO students (name, phone, email, state, gender)
SELECT 'Adam Hakim', '+60 12-890 1234', 'adam.hakim@example.com', 'Selangor', 'Male'
FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM students WHERE email = 'adam.hakim@example.com');
