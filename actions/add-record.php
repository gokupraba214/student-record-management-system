<?php
declare(strict_types=1);
require __DIR__ . '/../includes/bootstrap.php';
require_login();

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    redirect('../add-record.php');
}
if (!csrf_is_valid()) {
    set_flash('error', 'Your session expired. Please submit the form again.');
    redirect('../add-record.php');
}

$name = trim((string) ($_POST['name'] ?? ''));
$phone = trim((string) ($_POST['phone'] ?? ''));
$email = trim((string) ($_POST['email'] ?? ''));
$state = trim((string) ($_POST['state'] ?? ''));
$gender = (string) ($_POST['gender'] ?? '');
$states = ['Andhra Pradesh', 'Delhi', 'Gujarat', 'Karnataka', 'Kerala', 'Maharashtra', 'Punjab', 'Rajasthan', 'Tamil Nadu', 'Telangana', 'Uttar Pradesh', 'West Bengal', 'Other'];
$errors = [];
$nameLength = text_length($name);
$emailLength = text_length($email);

if ($name === '') {
    $errors['name'] = 'Name is required.';
} elseif ($nameLength === null || $nameLength > 20) {
    $errors['name'] = 'Name must be no more than 20 characters.';
}

$phoneDigits = preg_replace('/\D/', '', $phone);
if ($phone === '') {
    $errors['phone'] = 'Phone is required.';
} elseif (!preg_match('/^\+?[0-9\s().-]+$/', $phone) || $phoneDigits === null || strlen($phoneDigits) < 8) {
    $errors['phone'] = 'Enter a valid phone number containing at least 8 digits.';
}

if ($email === '') {
    $errors['email'] = 'Email is required.';
} elseif ($emailLength === null || $emailLength > 50) {
    $errors['email'] = 'Email must be no more than 50 characters.';
} elseif (filter_var($email, FILTER_VALIDATE_EMAIL) === false) {
    $errors['email'] = 'Enter a valid email address.';
}

if (!in_array($state, $states, true)) {
    $errors['state'] = 'Select a valid state.';
}
if (!in_array($gender, ['Male', 'Female'], true)) {
    $errors['gender'] = 'Select a gender.';
}

if ($errors !== []) {
    $_SESSION['form_errors'] = $errors;
    $_SESSION['form_old'] = ['name' => $name, 'phone' => $phone, 'email' => $email, 'state' => $state, 'gender' => $gender];
    redirect('../add-record.php');
}

$statement = $pdo->prepare(
    'INSERT INTO students (name, phone, email, state, gender) VALUES (:name, :phone, :email, :state, :gender)'
);
$statement->execute([
    'name' => $name,
    'phone' => $phone,
    'email' => $email,
    'state' => $state,
    'gender' => $gender,
]);

set_flash('success', 'Student record added successfully.');
redirect('../search-record.php');
