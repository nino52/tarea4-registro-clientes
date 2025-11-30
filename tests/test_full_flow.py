import time
from selenium.webdriver.common.by import By
from conftest import take_screenshot

def test_full_flow(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(1)
    take_screenshot(driver, "flujo_completo_inicio")

    driver.find_element(By.ID, "btn-new").click()
    time.sleep(1)

    driver.find_element(By.ID, "name").send_keys("Flow Test")
    driver.find_element(By.ID, "email").send_keys("flow@test.com")
    driver.find_element(By.ID, "phone").send_keys("8091111111")
    driver.find_element(By.ID, "address").send_keys("Test Ave")
    driver.find_element(By.ID, "date").send_keys("2024-11-03")
    driver.find_element(By.ID, "save-btn").click()

    time.sleep(1)
    take_screenshot(driver, "flujo_completo_creado")

    assert "Flow Test" in driver.page_source
