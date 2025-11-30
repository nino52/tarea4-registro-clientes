# pylint: disable=redefined-outer-name

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
import datetime

# Carpeta donde se guardarán las capturas
SCREENSHOT_DIR = "screenshots"

# Crear carpeta si no existe
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

@pytest.fixture
def driver():
    """Inicializa el navegador Chrome en modo normal."""
    options = Options()
    # options.add_argument("--headless")  # Si quieres ver el navegador, déjalo comentado
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


def take_screenshot(driver, name):
    """Guarda captura automática en screenshots/ con sello de tiempo."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{SCREENSHOT_DIR}/{name}_{timestamp}.png"
    driver.save_screenshot(filename)
    print(f"\n📸 Screenshot guardado: {filename}\n")

