
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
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


def create_test_student(driver):
    """Create a student record specifically for deletion testing."""
    import time

    login_as_admin(driver)

    driver.get(BASE_URL + "add-record.php")

    name = "Delete Test Student"
    email = f"delete{int(time.time())}@example.com"

    driver.find_element(By.ID, "student-name").send_keys(name)
    driver.find_element(By.ID, "student-phone").send_keys("0123456789")
    driver.find_element(By.ID, "student-email").send_keys(email)

    from selenium.webdriver.support.ui import Select

    Select(
        driver.find_element(By.ID, "student-state")
    ).select_by_value("Other")

    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "add-record-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("search-record.php")
    )

    return name, email


def test_confirm_delete_student_record(driver):
    """Test deleting a student record after confirming the dialog."""
    name, email = create_test_student(driver)

    # Locate the student record
    row = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                f"//tr[td[contains(text(), '{email}')]]"
            )
        )
    )

    student_id = row.get_attribute("id").replace("student-row-", "")

    # Click the Delete button
    driver.find_element(
        By.ID, f"delete-student-{student_id}"
    ).click()

    # Confirm the browser confirmation dialog
    alert = WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    assert alert.text == (
        "Are you sure you want to delete this student record?"
    )

    alert.accept()

    # Wait for the record to disappear
    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located(
            (By.ID, f"student-row-{student_id}")
        )
    )

    assert "Student record deleted successfully." in driver.find_element(
        By.TAG_NAME, "body"
    ).text

    assert email not in driver.find_element(
        By.TAG_NAME, "body"
    ).text


def test_cancel_delete_student_record(driver):
    """Test cancelling deletion and keeping the student record."""
    name, email = create_test_student(driver)

    # Locate the student record
    row = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                f"//tr[td[contains(text(), '{email}')]]"
            )
        )
    )

    student_id = row.get_attribute("id").replace("student-row-", "")

    # Click the Delete button
    driver.find_element(
        By.ID, f"delete-student-{student_id}"
    ).click()

    # Cancel the browser confirmation dialog
    alert = WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    assert alert.text == (
        "Are you sure you want to delete this student record?"
    )

    alert.dismiss()

    # Verify the record remains in the table
    assert driver.find_element(
        By.ID, f"student-row-{student_id}"
    ).is_displayed()

    assert email in driver.find_element(
        By.TAG_NAME, "body"
    ).text
