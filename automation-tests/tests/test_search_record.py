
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
    """Return actual student records, excluding the empty-state row."""
    rows = driver.find_elements(
        By.CSS_SELECTOR,
        "#student-records-table tbody tr"
    )

    return [
        row for row in rows
        if row.get_attribute("id") != "no-records-message"
    ]


def get_student_names(driver):
    """Extract student names from the results table."""
    return [
        row.find_elements(By.TAG_NAME, "td")[0].text
        for row in get_student_rows(driver)
    ]


def test_search_button_displays_all_records(driver):
    """Test that pressing Search without a name displays all records."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    # Leave the name search empty and click Search
    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("search-record.php")
    )

    rows = get_student_rows(driver)

    # Verify that records are displayed
    assert len(rows) > 0

    # Verify that the displayed result count matches the table rows
    result_count = driver.find_element(By.ID, "result-count").text

    assert result_count.startswith(str(len(rows)))


def test_search_student_by_name(driver):
    """Test searching for student records by name."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    search_input = driver.find_element(By.ID, "search-name")
    search_input.send_keys("Test Student")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("name=Test")
    )

    names = get_student_names(driver)

    assert len(names) > 0
    assert all("Test Student" in name for name in names)


def test_search_name_and_sort_ascending(driver):
    """Test searching by name and sorting matching records A-Z."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    # Search using a keyword
    driver.find_element(By.ID, "search-name").send_keys("a")

    # Select ascending order
    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("asc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=asc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    # Every result must contain the search keyword
    assert all("a" in name.casefold() for name in names)

    # Verify alphabetical ascending order
    assert names == sorted(names, key=str.casefold)


def test_search_name_and_sort_descending(driver):
    """Test searching by name and sorting matching records Z-A."""
    login_as_admin(driver)

    driver.get(BASE_URL + "search-record.php")

    # Search using a keyword
    driver.find_element(By.ID, "search-name").send_keys("a")

    # Select descending order
    Select(
        driver.find_element(By.ID, "sort-order")
    ).select_by_value("desc")

    driver.find_element(By.ID, "search-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("sort=desc")
    )

    names = get_student_names(driver)

    assert len(names) > 0

    # Every result must contain the search keyword
    assert all("a" in name.casefold() for name in names)

    # Verify alphabetical descending order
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
    assert names == sorted(names, key=str.casefold)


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

    # Verify every displayed record has Male gender
    for row in rows:
        columns = row.find_elements(By.TAG_NAME, "td")
        assert columns[4].text == "Male"
