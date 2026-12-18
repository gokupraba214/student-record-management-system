<?php
declare(strict_types=1);
require __DIR__ . '/includes/bootstrap.php';

if (isset($_SESSION['admin_id'])) {
    redirect('dashboard.php');
}

$pageTitle = 'Admin Login';
$loginError = $_SESSION['login_error'] ?? null;
unset($_SESSION['login_error']);
require __DIR__ . '/includes/header.php';
?>
<section class="login-card">
    <div class="login-mark" aria-hidden="true">SR</div>
    <h1>Admin Login</h1>
    <p class="muted">Sign in to manage student records.</p>
    <?php render_flash(); ?>
    <?php if (is_string($loginError)): ?>
        <div class="alert alert-error" id="login-message" role="alert"><?= h($loginError) ?></div>
    <?php endif; ?>
    <form action="actions/login.php" method="post" id="login-form" novalidate>
        <input type="hidden" name="csrf_token" value="<?= h(csrf_token()) ?>">
        <div class="form-group">
            <label for="username">Username</label>
            <input id="username" name="username" type="text" autocomplete="username" maxlength="50" required>
        </div>
        <div class="form-group">
            <label for="password">Password</label>
            <input id="password" name="password" type="password" autocomplete="current-password" required>
        </div>
        <button type="submit" class="button button-primary button-full" id="login-submit">Log In</button>
    </form>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
