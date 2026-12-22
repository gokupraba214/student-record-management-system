
def test_open_website(driver):
    driver.get("http://localhost/student-record-system/")

    assert "Student" in driver.title
