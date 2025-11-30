import time
from selenium.webdriver.common.by import By
from conftest import take_screenshot

def test_edit_client(driver):
    driver.get("http://localhost:8000/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("admin123")
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(1)

    # Crear cliente antes de editar
    driver.find_element(By.ID, "btn-new").click()
    time.sleep(0.5)

    driver.find_element(By.ID, "name").send_keys("Cliente Original")
    driver.find_element(By.ID, "email").send_keys("original@test.com")
    driver.find_element(By.ID, "phone").send_keys("8094444444")
    driver.find_element(By.ID, "address").send_keys("Dirección 1")
    driver.find_element(By.ID, "date").send_keys("2024-11-10")
    driver.find_element(By.ID, "save-btn").click()

    time.sleep(1)

    # Ahora editar
    driver.find_element(By.CSS_SELECTOR, ".edit-btn").click()
    time.sleep(1)

    name = driver.find_element(By.ID, "name")
    name.clear()
    name.send_keys("Cliente Editado")

    take_screenshot(driver, "editar_cliente_form")

    driver.find_element(By.ID, "save-btn").click()
    time.sleep(1)

    take_screenshot(driver, "editar_cliente_lista")

    assert "Cliente Editado" in driver.page_source
