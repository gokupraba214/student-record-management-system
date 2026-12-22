
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://localhost/student-record-system/"

ORIGINAL_PASSWORD = "Admin@123"
TEMPORARY_PASSWORD = "TempPass456"


def login_as_admin(driver, password=ORIGINAL_PASSWORD):
    """Log in using the supplied admin password."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("dashboard.php")
    )


def submit_password_change(driver, new_password, confirm_password):
    """Submit the change password form."""
    driver.get(BASE_URL + "change-password.php")

    driver.find_element(
        By.ID, "new-password"
    ).send_keys(new_password)

    driver.find_element(
        By.ID, "confirm-password"
    ).send_keys(confirm_password)

    driver.find_element(
        By.ID, "change-password-submit"
    ).click()


def test_change_password_successfully(driver):
    """Test successful password change and restore the original password."""
    login_as_admin(driver)

    password_change_attempted = False

    try:
        submit_password_change(
            driver,
            TEMPORARY_PASSWORD,
            TEMPORARY_PASSWORD
        )

        password_change_attempted = True

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.TAG_NAME, "body"),
                "Your password has been updated successfully."
            )
        )

    finally:
        if password_change_attempted:
            submit_password_change(
                driver,
                ORIGINAL_PASSWORD,
                ORIGINAL_PASSWORD
            )

            WebDriverWait(driver, 10).until(
                EC.text_to_be_present_in_element(
                    (By.TAG_NAME, "body"),
                    "Your password has been updated successfully."
                )
            )


def test_new_password_less_than_8_characters(driver):
    """Test validation when the new password is shorter than 8 characters."""
    login_as_admin(driver)

    submit_password_change(
        driver,
        "short",
        "short"
    )

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "new-password-error"),
            "New password must be at least 8 characters."
        )
    )

    error = driver.find_element(By.ID, "new-password-error")
    assert "New password must be at least 8 characters." in error.text


def test_confirm_password_less_than_8_characters(driver):
    """Test validation when the confirmation password is shorter than 8 characters."""
    login_as_admin(driver)

    submit_password_change(
        driver,
        "ValidPass123",
        "short"
    )

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "confirm-password-error"),
            "Confirmation password must be at least 8 characters."
        )
    )

    error = driver.find_element(By.ID, "confirm-password-error")
    assert "Confirmation password must be at least 8 characters." in error.text


def test_password_mismatch(driver):
    """Test validation when the two passwords do not match."""
    login_as_admin(driver)

    submit_password_change(
        driver,
        "ValidPass123",
        "DifferentPass456"
    )

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "confirm-password-error"),
            "The passwords do not match."
        )
    )

    error = driver.find_element(By.ID, "confirm-password-error")
    assert "The passwords do not match." in error.text
