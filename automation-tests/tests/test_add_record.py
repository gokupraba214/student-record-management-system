
import time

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


def test_add_valid_student_record(driver):
    """Test adding a student record with valid information."""
    login_as_admin(driver)

    driver.get(BASE_URL + "add-record.php")

    driver.find_element(By.ID, "student-name").send_keys("Test Student")
    driver.find_element(By.ID, "student-phone").send_keys("0123456789")

    email = f"test{int(time.time())}@example.com"
    driver.find_element(By.ID, "student-email").send_keys(email)

    Select(
        driver.find_element(By.ID, "student-state")
    ).select_by_value("Other")

    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "add-record-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("search-record.php")
    )

    assert "search-record.php" in driver.current_url

    assert "Student record added successfully." in driver.find_element(
        By.TAG_NAME, "body"
    ).text


def test_add_record_with_empty_fields(driver):
    """Test validation when all required fields are empty."""
    login_as_admin(driver)

    driver.get(BASE_URL + "add-record.php")

    driver.find_element(By.ID, "add-record-submit").click()

    # Wait for all server-side validation messages
    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "name-error"),
            "Name is required."
        )
    )

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "phone-error"),
            "Phone is required."
        )
    )

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "email-error"),
            "Email is required."
        )
    )

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "state-error"),
            "Select a valid state."
        )
    )

    wait.until(
        EC.text_to_be_present_in_element(
            (By.ID, "gender-error"),
            "Select a gender."
        )
    )

    # Verify validation messages
    assert "Name is required." in driver.find_element(
        By.ID, "name-error"
    ).text

    assert "Phone is required." in driver.find_element(
        By.ID, "phone-error"
    ).text

    assert "Email is required." in driver.find_element(
        By.ID, "email-error"
    ).text

    assert "Select a valid state." in driver.find_element(
        By.ID, "state-error"
    ).text

    assert "Select a gender." in driver.find_element(
        By.ID, "gender-error"
    ).text


def test_add_record_with_invalid_phone(driver):
    """Test validation for a phone number containing fewer than 8 digits."""
    login_as_admin(driver)

    driver.get(BASE_URL + "add-record.php")

    driver.find_element(By.ID, "student-name").send_keys("Invalid Phone")
    driver.find_element(By.ID, "student-phone").send_keys("123")

    email = f"invalidphone{int(time.time())}@example.com"
    driver.find_element(By.ID, "student-email").send_keys(email)

    Select(
        driver.find_element(By.ID, "student-state")
    ).select_by_value("Other")

    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "add-record-submit").click()

    phone_error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "phone-error"))
    )

    assert "at least 8 digits" in phone_error.text


def test_add_record_with_invalid_email(driver):
    """Test validation for an incorrectly formatted email address."""
    login_as_admin(driver)

    driver.get(BASE_URL + "add-record.php")

    driver.find_element(By.ID, "student-name").send_keys("Invalid Email")
    driver.find_element(By.ID, "student-phone").send_keys("0123456789")
    driver.find_element(By.ID, "student-email").send_keys("invalid-email")

    Select(
        driver.find_element(By.ID, "student-state")
    ).select_by_value("Other")

    driver.find_element(By.ID, "gender-male").click()
    driver.find_element(By.ID, "add-record-submit").click()

    email_error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "email-error"))
    )

    assert "valid email address" in email_error.text
