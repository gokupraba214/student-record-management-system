<?php
declare(strict_types=1);
require __DIR__ . '/includes/bootstrap.php';
require_login();

$searchName = trim((string) ($_GET['name'] ?? ''));
$sort = (string) ($_GET['sort'] ?? 'asc');
$sort = in_array($sort, ['asc', 'desc'], true) ? $sort : 'asc';
$gender = (string) ($_GET['gender'] ?? '');
$gender = in_array($gender, ['Male', 'Female'], true) ? $gender : '';

$sql = 'SELECT id, name, phone, email, state, gender FROM students';
$conditions = [];
$parameters = [];
if ($searchName !== '') {
    $conditions[] = 'name LIKE :name';
    $parameters['name'] = '%' . $searchName . '%';
}
if ($gender !== '') {
    $conditions[] = 'gender = :gender';
    $parameters['gender'] = $gender;
}
if ($conditions !== []) {
    $sql .= ' WHERE ' . implode(' AND ', $conditions);
}
$sql .= ' ORDER BY name ' . strtoupper($sort) . ', id ASC';
$statement = $pdo->prepare($sql);
$statement->execute($parameters);
$students = $statement->fetchAll();

$pageTitle = 'Search Student Records';
$activePage = 'search-record';
require __DIR__ . '/includes/header.php';
?>
<section class="page-heading">
    <div>
        <p class="eyebrow">STUDENT MANAGEMENT</p>
        <h1>Search Student Records</h1>
        <p class="muted">Search by name, sort results, or filter by gender.</p>
    </div>
    <a class="button button-primary" href="add-record.php" id="search-add-student">Add Student</a>
</section>
<?php render_flash(); ?>
<section class="panel search-panel">
    <form action="search-record.php" method="get" id="search-form" class="search-form">
        <div class="form-group search-input-group">
            <label for="search-name">Student name</label>
            <input id="search-name" name="name" type="search" value="<?= h($searchName) ?>" placeholder="Search all records by name">
        </div>
        <div class="form-group">
            <label for="sort-order">Sort by name</label>
            <select id="sort-order" name="sort">
                <option value="asc"<?= $sort === 'asc' ? ' selected' : '' ?>>Ascending (A–Z)</option>
                <option value="desc"<?= $sort === 'desc' ? ' selected' : '' ?>>Descending (Z–A)</option>
            </select>
        </div>
        <div class="form-group">
            <label for="filter-gender">Filter by gender</label>
            <select id="filter-gender" name="gender">
                <option value=""<?= $gender === '' ? ' selected' : '' ?>>All genders</option>
                <option value="Male"<?= $gender === 'Male' ? ' selected' : '' ?>>Male</option>
                <option value="Female"<?= $gender === 'Female' ? ' selected' : '' ?>>Female</option>
            </select>
        </div>
        <button type="submit" class="button button-primary" id="search-submit">Search</button>
        <a class="button button-secondary" href="search-record.php" id="search-reset">Clear</a>
    </form>
</section>
<section class="panel table-panel">
    <div class="table-heading">
        <h2>Student records</h2>
        <span class="result-count" id="result-count"><?= count($students) ?> result<?= count($students) === 1 ? '' : 's' ?></span>
    </div>
    <div class="table-scroll">
        <table id="student-records-table">
            <thead>
            <tr>
                <th scope="col">Name</th>
                <th scope="col">Phone</th>
                <th scope="col">Email</th>
                <th scope="col">State</th>
                <th scope="col">Gender</th>
                <th scope="col">Action</th>
            </tr>
            </thead>
            <tbody>
            <?php if ($students === []): ?>
                <tr><td class="empty-state" colspan="6" id="no-records-message">No student records found.</td></tr>
            <?php else: ?>
                <?php foreach ($students as $student): ?>
                    <tr id="student-row-<?= (int) $student['id'] ?>">
                        <td><?= h((string) $student['name']) ?></td>
                        <td><?= h((string) $student['phone']) ?></td>
                        <td><?= h((string) $student['email']) ?></td>
                        <td><?= h((string) $student['state']) ?></td>
                        <td><?= h((string) $student['gender']) ?></td>
                        <td>
                            <form action="actions/delete-record.php" method="post" class="inline-form" onsubmit="return confirm('Are you sure you want to delete this student record?');">
                                <input type="hidden" name="csrf_token" value="<?= h(csrf_token()) ?>">
                                <input type="hidden" name="student_id" value="<?= (int) $student['id'] ?>">
                                <button type="submit" class="button button-danger button-small" id="delete-student-<?= (int) $student['id'] ?>">Delete</button>
                            </form>
                        </td>
                    </tr>
                <?php endforeach; ?>
            <?php endif; ?>
            </tbody>
        </table>
    </div>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
