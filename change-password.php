<?php
declare(strict_types=1);
require __DIR__ . '/includes/bootstrap.php';
require_login();

$pageTitle = 'Change Password';
$activePage = 'change-password';
$passwordErrors = $_SESSION['password_errors'] ?? [];
unset($_SESSION['password_errors']);
require __DIR__ . '/includes/header.php';
?>
<section class="page-heading">
    <div>
        <p class="eyebrow">ACCOUNT SECURITY</p>
        <h1>Change Password</h1>
        <p class="muted">Choose a new password with at least 8 characters.</p>
    </div>
</section>
<?php render_flash(); ?>
<section class="panel form-panel narrow-panel">
    <form action="actions/change-password.php" method="post" id="change-password-form" novalidate>
        <input type="hidden" name="csrf_token" value="<?= h(csrf_token()) ?>">
        <div class="form-group">
            <label for="new-password">New password</label>
            <input id="new-password" name="new_password" type="password" autocomplete="new-password" required>
            <span class="field-error" id="new-password-error"><?= h((string) ($passwordErrors['new_password'] ?? '')) ?></span>
        </div>
        <div class="form-group">
            <label for="confirm-password">Confirm new password</label>
            <input id="confirm-password" name="confirm_password" type="password" autocomplete="new-password" required>
            <span class="field-error" id="confirm-password-error"><?= h((string) ($passwordErrors['confirm_password'] ?? '')) ?></span>
        </div>
        <button type="submit" class="button button-primary" id="change-password-submit">Update Password</button>
    </form>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
