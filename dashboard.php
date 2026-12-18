<?php
declare(strict_types=1);
require __DIR__ . '/includes/bootstrap.php';
require_login();

$studentCount = (int) $pdo->query('SELECT COUNT(*) FROM students')->fetchColumn();
$adminName = (string) $_SESSION['admin_username'];
$pageTitle = 'Dashboard';
$activePage = 'dashboard';
require __DIR__ . '/includes/header.php';
?>
<section class="page-heading">
    <div>
        <p class="eyebrow">OVERVIEW</p>
        <h1>Dashboard</h1>
        <p class="muted">Welcome back, <?= h($adminName) ?>. Here is your student record summary.</p>
    </div>
    <a class="button button-primary" id="dashboard-add-student" href="add-record.php">Add Student</a>
</section>
<?php render_flash(); ?>
<section class="summary-grid" aria-label="System summary">
    <article class="summary-card">
        <span class="summary-label">Total students</span>
        <strong class="summary-value" id="student-count"><?= $studentCount ?></strong>
        <span class="summary-note">Student records in the system</span>
    </article>
    <article class="summary-card summary-card-blue">
        <span class="summary-label">Quick action</span>
        <strong class="summary-value">Find a record</strong>
        <a href="search-record.php" id="dashboard-search-link">Search students</a>
    </article>
</section>
<section class="panel welcome-panel">
    <h2>Manage student information</h2>
    <p>Use the navigation to add records, search and sort students, remove records, or update your admin password.</p>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
