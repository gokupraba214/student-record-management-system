<?php
declare(strict_types=1);
require __DIR__ . '/../includes/bootstrap.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    redirect('../index.php');
}
if (!csrf_is_valid()) {
    $_SESSION['login_error'] = 'Your session expired. Please try again.';
    redirect('../index.php');
}

$username = trim((string) ($_POST['username'] ?? ''));
$password = (string) ($_POST['password'] ?? '');
$statement = $pdo->prepare('SELECT id, username, password_hash FROM admins WHERE username = :username LIMIT 1');
$statement->execute(['username' => $username]);
$admin = $statement->fetch();

if ($admin === false || !password_verify($password, (string) $admin['password_hash'])) {
    $_SESSION['login_error'] = 'Invalid username or password.';
    redirect('../index.php');
}

session_regenerate_id(true);
$_SESSION['admin_id'] = (int) $admin['id'];
$_SESSION['admin_username'] = (string) $admin['username'];
unset($_SESSION['csrf_token']);
redirect('../dashboard.php');
