
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://localhost/student-record-system/"


def test_valid_login(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("Admin@123")
    driver.find_element(By.ID, "login-submit").click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("dashboard.php")
    )

    assert "dashboard.php" in driver.current_url


def test_invalid_username(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("Admin@123")
    driver.find_element(By.ID, "login-submit").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-message"))
    )

    assert error.is_displayed()


def test_invalid_password(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("WrongPass123")
    driver.find_element(By.ID, "login-submit").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-message"))
    )

    assert error.is_displayed()


def test_invalid_username_and_password(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("wronguser")
    driver.find_element(By.ID, "password").send_keys("WrongPass123")
    driver.find_element(By.ID, "login-submit").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "login-message"))
    )

    assert error.is_displayed()
