import time
from selenium.webdriver.common.by import By
from conftest import take_screenshot

def test_create_client(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    driver.find_element(By.ID, "btn-new").click()
    time.sleep(0.5)

    driver.find_element(By.ID, "name").send_keys("Juan Pérez")
    driver.find_element(By.ID, "email").send_keys("juan@test.com")
    driver.find_element(By.ID, "phone").send_keys("8090000000")
    driver.find_element(By.ID, "address").send_keys("Sto Dgo")
    driver.find_element(By.ID, "date").send_keys("2024-11-01")

    take_screenshot(driver, "crear_cliente_form")

    driver.find_element(By.ID, "save-btn").click()
    time.sleep(1)

    take_screenshot(driver, "crear_cliente_lista")

    assert "Juan Pérez" in driver.page_source
