<?php
declare(strict_types=1);
require __DIR__ . '/../includes/bootstrap.php';
require_login();

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    redirect('../change-password.php');
}
if (!csrf_is_valid()) {
    set_flash('error', 'Your session expired. Please submit the form again.');
    redirect('../change-password.php');
}

$newPassword = (string) ($_POST['new_password'] ?? '');
$confirmPassword = (string) ($_POST['confirm_password'] ?? '');
$errors = [];

if (strlen($newPassword) < 8) {
    $errors['new_password'] = 'New password must be at least 8 characters.';
}
if (strlen($confirmPassword) < 8) {
    $errors['confirm_password'] = 'Confirmation password must be at least 8 characters.';
}
if ($newPassword !== $confirmPassword) {
    $errors['confirm_password'] = isset($errors['confirm_password'])
        ? $errors['confirm_password'] . ' The passwords do not match.'
        : 'The passwords do not match.';
}

if ($errors !== []) {
    $_SESSION['password_errors'] = $errors;
    redirect('../change-password.php');
}

$statement = $pdo->prepare('UPDATE admins SET password_hash = :password_hash WHERE id = :id');
$statement->execute([
    'password_hash' => password_hash($newPassword, PASSWORD_DEFAULT),
    'id' => (int) $_SESSION['admin_id'],
]);

if ($statement->rowCount() !== 1) {
    set_flash('error', 'The admin account could not be updated. Please sign in again.');
} else {
    set_flash('success', 'Your password has been updated successfully.');
}
redirect('../change-password.php');
