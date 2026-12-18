<?php
declare(strict_types=1);
require __DIR__ . '/../includes/bootstrap.php';
require_login();

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    redirect('../search-record.php');
}
if (!csrf_is_valid()) {
    set_flash('error', 'Your session expired. Please try again.');
    redirect('../search-record.php');
}

$studentId = filter_var($_POST['student_id'] ?? null, FILTER_VALIDATE_INT);
if ($studentId === false || $studentId === null || $studentId < 1) {
    set_flash('error', 'The selected student record is invalid.');
    redirect('../search-record.php');
}

$statement = $pdo->prepare('DELETE FROM students WHERE id = :id');
$statement->execute(['id' => $studentId]);
if ($statement->rowCount() === 0) {
    set_flash('error', 'The student record was not found.');
} else {
    set_flash('success', 'Student record deleted successfully.');
}
redirect('../search-record.php');
