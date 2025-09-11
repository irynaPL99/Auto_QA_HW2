import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    # Инициализация WebDriver
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    # open site
    driver.get("http://uitestingplayground.com/textinput")
    # Максимизация окна
    driver.maximize_window()
    # Передача драйвера в тест
    yield driver
    # Закрытие браузера
    driver.quit()

def test_success_auth(driver):
    #wait = WebDriverWait(driver, 15)
    input_field = driver.find_element(By.ID, "newButtonName")
    input_field.send_keys("ITCH")

    blue_button = driver.find_element(By.ID, "updatingButton")
    blue_button.click()

    # check updating text
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "updatingButton"), "ITCH")
    )

    # check text
    assert blue_button.text == "ITCH"

