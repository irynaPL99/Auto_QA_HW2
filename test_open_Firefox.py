import pytest
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture
def setup_browser():
    driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    driver.maximize_window()
    # Передача драйвера в тест:
    yield driver
    driver.quit()

def test_payment_methods_section(setup_browser):
    driver = setup_browser
    driver.get("https://itcareerhub.de/ru")
    payment_methods_link=driver.find_element(By.LINK_TEXT, "Способы оплаты")
    payment_methods_link.click()
    driver.save_screenshot("payment_methods_screenshot_firefox.png")
    sleep(5)