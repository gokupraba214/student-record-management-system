# Student Record Management System

Plain PHP 8+, MySQL/MariaDB, HTML, CSS, and JavaScript application for XAMPP.

## Setup with XAMPP

1. Copy this project folder to `C:\xampp\htdocs\student-record-system`.
2. Start Apache and MySQL from the XAMPP Control Panel.
3. Open `http://localhost/phpmyadmin/`, select **Import**, choose `database/student_records.sql`, and click **Import**. This single file creates the `student_record_system` database and tables, adds the default admin if it does not already exist, and inserts the dummy sample students if they are not already present.
4. If your local MySQL root account has a password, update `$databasePassword` in `config/database.php`. The XAMPP default is an empty password.
5. Open `http://localhost/student-record-system/`.

The SQL uses each sample email to skip records that have already been imported, so it can be imported again without duplicating those samples. The website does not automatically insert sample data.

Initial admin credentials:

- Username: `admin`
- Password: `Admin@123`

Change the initial password after signing in. The SQL stores a `password_hash()`-generated hash, not the plain-text password.

## Modules

- Admin login/logout with PHP sessions, password hashing, and CSRF protection.
- Student record creation with server-side validation.
- Name search, ascending/descending name sort, and Male-only filtering.
- Confirm-before-delete using the browser's standard confirmation dialog.
- Admin password change with minimum-length and confirmation validation.
