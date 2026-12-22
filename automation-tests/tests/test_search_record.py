
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://localhost/student-record-system/"


def login_as_admin(driver):
    """Log in using the default admin credentials."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("Admin@123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("dashboard.php")
    )


def get_student_rows(driver):
    """Return student records as text data without stale WebElement references."""

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.ID, "student-records-table")
        )
    )

    return driver.execute_script("""
        const rows = document.querySelectorAll(
            '#student-records-table tbody tr'
        );

        return Array.from(rows)
            .filter(row => !row.querySelector('#no-records-message'))
            .map(row =>
                Array.from(row.querySelectorAll('td'))
                    .map(cell => cell.innerText.trim())
            );
    """)


def get_student_names(driver):
    """Extract student names from the results table."""
    return [
        row[0]
        for row in get_student_rows(driver)
    ]


def test_search_button_displays_all_records(driver):
    """Test that pressing Search without a name displays all records."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("search-record.php")
    )

    rows = get_student_rows(driver)

    assert len(rows) > 0

    result_count = driver.find_element(
        By.ID, "result-count"
    ).text

    displayed_count = int(result_count.split()[0])

    assert displayed_count == len(rows)


def test_search_student_by_name(driver):
    """Test searching by name and displaying all matching student data."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    driver.find_element(
        By.ID, "search-name"
    ).send_keys("Test Student")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("name=Test")
    )

    rows = get_student_rows(driver)
    names = get_student_names(driver)

    assert len(rows) > 0

    assert all(
        "Test Student" in name
        for name in names
    )

    for row in rows:
        assert len(row) == 6

        for column in row[:5]:
            assert column.strip() != ""


def test_search_name_and_sort_ascending(driver):
    """Test searching by name and sorting matching records A-Z."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    driver.find_element(
        By.ID, "search-name"
    ).send_keys("a")

    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("asc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=asc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    assert all(
        "a" in name.casefold()
        for name in names
    )

    assert names == sorted(
        names,
        key=str.casefold
    )


def test_search_name_and_sort_descending(driver):
    """Test searching by name and sorting matching records Z-A."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    driver.find_element(
        By.ID, "search-name"
    ).send_keys("a")

    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("desc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=desc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    assert all(
        "a" in name.casefold()
        for name in names
    )

    assert names == sorted(
        names,
        key=str.casefold,
        reverse=True
    )


def test_sort_students_ascending(driver):
    """Test sorting all student names in ascending order."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("asc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=asc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    assert names == sorted(
        names,
        key=str.casefold
    )


def test_sort_students_descending(driver):
    """Test sorting all student names in descending order."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("desc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=desc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    assert names == sorted(
        names,
        key=str.casefold,
        reverse=True
    )


def test_filter_students_by_male_gender(driver):
    """Test filtering student records by Male gender."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    Select(
        driver.find_element(By.ID, "filter-gender")
    ).select_by_value("Male")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("gender=Male")
    )

    rows = get_student_rows(driver)

    assert len(rows) > 0

    for row in rows:
        assert row[4] == "Male"
