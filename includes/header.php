<?php
$pageTitle = $pageTitle ?? 'Student Record System';
$isLoggedIn = isset($_SESSION['admin_id']);
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?= h($pageTitle) ?> | Student Record System</title>
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<div class="app-shell<?= $isLoggedIn ? '' : ' auth-shell' ?>">
    <?php if ($isLoggedIn): ?>
        <header class="topbar">
            <button type="button" class="menu-toggle" id="menu-toggle" aria-label="Toggle navigation" aria-expanded="false">☰</button>
            <a class="brand" href="dashboard.php">Student Records</a>
            <span class="admin-label">Signed in as <?= h((string) $_SESSION['admin_username']) ?></span>
        </header>
        <?php require __DIR__ . '/sidebar.php'; ?>
        <main class="main-content">
    <?php else: ?>
        <main class="auth-main">
    <?php endif; ?>
