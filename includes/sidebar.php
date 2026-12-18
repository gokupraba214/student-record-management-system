<nav class="sidebar" id="sidebar" aria-label="Main navigation">
    <div class="sidebar-heading">Administration</div>
    <a class="nav-link<?= ($activePage ?? '') === 'dashboard' ? ' active' : '' ?>" href="dashboard.php" id="nav-dashboard">Dashboard</a>
    <a class="nav-link<?= ($activePage ?? '') === 'add-record' ? ' active' : '' ?>" href="add-record.php" id="nav-add-record">Add Student</a>
    <a class="nav-link<?= ($activePage ?? '') === 'search-record' ? ' active' : '' ?>" href="search-record.php" id="nav-search-record">Search Records</a>
    <a class="nav-link<?= ($activePage ?? '') === 'change-password' ? ' active' : '' ?>" href="change-password.php" id="nav-change-password">Change Password</a>
    <form class="logout-form" action="actions/logout.php" method="post">
        <input type="hidden" name="csrf_token" value="<?= h(csrf_token()) ?>">
        <button type="submit" class="nav-link logout-button" id="logout-button">Log Out</button>
    </form>
</nav>
