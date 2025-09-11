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
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
    # Максимизация окна
    driver.maximize_window()
    # Передача драйвера в тест
    yield driver
    # Закрытие браузера
    driver.quit()

def test_attribut_alt(driver):
    # Ждём, пока появится изображение с alt="award"
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "img[alt='award']"))
    )

    # Собираем все картинки
    images = driver.find_elements(By.CSS_SELECTOR, "img")

    # Выводим в консоль количество и список alt
    print(f"Найдено изображений: {len(images)}")
    for i, img in enumerate(images, start=1):
        print(f"{i}: alt='{img.get_attribute('alt')}', src='{img.get_attribute('src')}'")

    # list(индексация с 0)
    #1: alt='', src='http...hands-on-icon.png'
    #2: alt='compass', src='htt...png'
    #3: alt='calendar', src='ht..'
    #4: alt='award', src='ht...
    third_img = images[3]

    alt_value = third_img.get_attribute("alt")
    assert alt_value == "award", f"Ожидали alt='award', а получили '{alt_value}'"
    print("Тест пройден: у третьего изображения alt='award'")






