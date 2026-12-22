
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://localhost/student-record-system/"
INVALID_LOGIN_MESSAGE = "Invalid username or password."


def test_valid_login(driver):
    """Test login using valid username and password."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("Admin@123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("dashboard.php")
    )

    assert "dashboard.php" in driver.current_url


def test_invalid_username(driver):
    """Test login using an invalid username."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("Admin@123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "login-message"),
            INVALID_LOGIN_MESSAGE
        )
    )

    error = driver.find_element(By.ID, "login-message")
    assert INVALID_LOGIN_MESSAGE in error.text


def test_invalid_password(driver):
    """Test login using an invalid password."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("WrongPass123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "login-message"),
            INVALID_LOGIN_MESSAGE
        )
    )

    error = driver.find_element(By.ID, "login-message")
    assert INVALID_LOGIN_MESSAGE in error.text


def test_invalid_username_and_password(driver):
    """Test login using both an invalid username and password."""
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("WrongPass123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "login-message"),
            INVALID_LOGIN_MESSAGE
        )
    )

    error = driver.find_element(By.ID, "login-message")
    assert INVALID_LOGIN_MESSAGE in error.text
