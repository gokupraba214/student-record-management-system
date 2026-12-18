<?php
declare(strict_types=1);
require __DIR__ . '/includes/bootstrap.php';
require_login();

$pageTitle = 'Add Student Record';
$activePage = 'add-record';
$errors = $_SESSION['form_errors'] ?? [];
$old = $_SESSION['form_old'] ?? [];
unset($_SESSION['form_errors'], $_SESSION['form_old']);
$states = ['Andhra Pradesh', 'Delhi', 'Gujarat', 'Karnataka', 'Kerala', 'Maharashtra', 'Punjab', 'Rajasthan', 'Tamil Nadu', 'Telangana', 'Uttar Pradesh', 'West Bengal', 'Other'];
require __DIR__ . '/includes/header.php';
?>
<section class="page-heading">
    <div>
        <p class="eyebrow">STUDENT MANAGEMENT</p>
        <h1>Add Student Record</h1>
        <p class="muted">Enter the student details below. Fields marked required must be completed.</p>
    </div>
</section>
<?php render_flash(); ?>
<section class="panel form-panel">
    <form action="actions/add-record.php" method="post" id="add-record-form" novalidate>
        <input type="hidden" name="csrf_token" value="<?= h(csrf_token()) ?>">
        <div class="form-grid">
            <div class="form-group">
                <label for="student-name">Name <span class="required">*</span></label>
                <input id="student-name" name="name" type="text" maxlength="20" required value="<?= h((string) ($old['name'] ?? '')) ?>">
                <span class="field-error" id="name-error"><?= h((string) ($errors['name'] ?? '')) ?></span>
            </div>
            <div class="form-group">
                <label for="student-phone">Phone <span class="required">*</span></label>
                <input id="student-phone" name="phone" type="tel" maxlength="30" required value="<?= h((string) ($old['phone'] ?? '')) ?>">
                <span class="field-error" id="phone-error"><?= h((string) ($errors['phone'] ?? '')) ?></span>
            </div>
            <div class="form-group">
                <label for="student-email">Email <span class="required">*</span></label>
                <input id="student-email" name="email" type="email" maxlength="50" required value="<?= h((string) ($old['email'] ?? '')) ?>">
                <span class="field-error" id="email-error"><?= h((string) ($errors['email'] ?? '')) ?></span>
            </div>
            <div class="form-group">
                <label for="student-state">State <span class="required">*</span></label>
                <select id="student-state" name="state" required>
                    <option value="">Select a state</option>
                    <?php foreach ($states as $state): ?>
                        <option value="<?= h($state) ?>"<?= ($old['state'] ?? '') === $state ? ' selected' : '' ?>><?= h($state) ?></option>
                    <?php endforeach; ?>
                </select>
                <span class="field-error" id="state-error"><?= h((string) ($errors['state'] ?? '')) ?></span>
            </div>
            <fieldset class="form-group gender-group">
                <legend>Gender <span class="required">*</span></legend>
                <label class="radio-label"><input id="gender-male" name="gender" type="radio" value="Male"<?= ($old['gender'] ?? '') === 'Male' ? ' checked' : '' ?>> Male</label>
                <label class="radio-label"><input id="gender-female" name="gender" type="radio" value="Female"<?= ($old['gender'] ?? '') === 'Female' ? ' checked' : '' ?>> Female</label>
                <span class="field-error" id="gender-error"><?= h((string) ($errors['gender'] ?? '')) ?></span>
            </fieldset>
        </div>
        <div class="form-actions">
            <button type="submit" class="button button-primary" id="add-record-submit">Save Student</button>
            <a class="button button-secondary" href="search-record.php" id="add-record-cancel">Cancel</a>
        </div>
    </form>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
