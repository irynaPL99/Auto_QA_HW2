import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


# Задание 1: Проверка текста в iframe. Убедиться, что текст отображается на странице.
def test_text_in_iframe(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/iframes.html")
    # variant 1:
    ### iframe = driver.find_element(By.ID,'my-iframe')
    # iframe = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.XPATH, "//iframe[@src='content.html']"))
    # )
    # driver.switch_to.frame(iframe)
    #  ищем все параграфы
    # paragraphs = driver.find_elements(By.TAG_NAME,'p')
    # # ищем текст
    # expected_text = "semper posuere integer et senectus justo curabitur."
    # result = any(expected_text in p.text for p in paragraphs)
    # assert result, f"Текст '{expected_text}' не найден в iframe"


    # variant 2
    # ждём iframe и ПЕРЕКЛЮЧАЕМСЯ
    WebDriverWait(driver, 10).until(
        EC.frame_to_be_available_and_switch_to_it((By.XPATH, "//iframe[@src='content.html']"))
    )
    expected_text = "semper posuere integer et senectus justo curabitur."
    # ждём, пока хотя бы один <p> с нужным текстом станет видимым
    text_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, f"//p[@class='lead' and contains(., 'semper posuere')]")
        )
    )
    assert text_element.is_displayed(), "Текст не отображается"
    assert expected_text in text_element.text, f"Текст '{expected_text}' не найден"
    # Вернуться к основному содержимому
    driver.switch_to.default_content()



