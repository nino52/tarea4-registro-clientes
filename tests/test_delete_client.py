import time
from selenium.webdriver.common.by import By
from conftest import take_screenshot

def test_delete_client(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(1)

    # Crear cliente antes de eliminar
    driver.find_element(By.ID, "btn-new").click()
    time.sleep(0.5)

    driver.find_element(By.ID, "name").send_keys("Cliente a borrar")
    driver.find_element(By.ID, "email").send_keys("delete@test.com")
    driver.find_element(By.ID, "phone").send_keys("8095555555")
    driver.find_element(By.ID, "address").send_keys("Dirección 2")
    driver.find_element(By.ID, "date").send_keys("2024-11-20")
    driver.find_element(By.ID, "save-btn").click()

    time.sleep(1)

    take_screenshot(driver, "eliminar_cliente_antes")

    driver.find_element(By.CSS_SELECTOR, ".del-btn").click()
    driver.switch_to.alert.accept()

    time.sleep(1)

    take_screenshot(driver, "eliminar_cliente_despues")

    assert "Cliente a borrar" not in driver.page_source
