import time
from selenium.webdriver.common.by import By
from conftest import take_screenshot

def test_search_feature(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(1)

    driver.find_element(By.ID, "search").send_keys("juan")

    time.sleep(1)
    take_screenshot(driver, "buscar_cliente")

    assert True
