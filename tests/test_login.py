import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from conftest import take_screenshot

def test_login_success(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123" + Keys.ENTER)

    time.sleep(1)
    take_screenshot(driver, "login_exitoso")

    assert "index.html" in driver.current_url


def test_login_fail(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("wrong")
    driver.find_element(By.ID, "password").send_keys("incorrecto" + Keys.ENTER)

    time.sleep(1)
    take_screenshot(driver, "login_fallido")

    error = driver.find_element(By.ID, "login-error")
    assert error.is_displayed()
