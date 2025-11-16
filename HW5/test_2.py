import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Задание 2: Тестирование Drag & Drop (Перетаскивание изображения в корзину)
# Захватить первую фотографию (верхний левый элемент). Перетащить её в область корзины (Trash).
# Проверить, что после перемещения:
# В корзине появилась одна фотография.
# В основной области осталось 3 фотографии.
# Ожидаемый результат:
# Фотография успешно перемещается в корзину.
# Вне корзины остаются 3 фотографии.

def test_drag_and_drop(driver):
    driver.get("https://www.globalsqa.com/demo-site/draganddrop/")
    wait = WebDriverWait(driver, 10)

    # variant 1
    accept_button = wait.until(EC.visibility_of_element_located((By.XPATH, "(//p[@class='fc-button-label'])[1]")))
    accept_button.click()
    wait = WebDriverWait(driver, 20)
    # Ждем iframe и переключаемся в него
    iframe = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "iframe.demo-frame")))
    driver.switch_to.frame(iframe)
    # Находим первую фотографию и корзину
    image = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#gallery li")))
    trash = driver.find_element(By.ID, "trash")
    # Перетаскиваем фотографию в корзину
    actions = ActionChains(driver)
    actions.click_and_hold(image).move_to_element(trash).release().perform()
    time.sleep(1)  # ждем, пока JS обработает событие/ Ожидание завершения анимации

    # variant 2
    # iframe = wait.until(
    #     EC.frame_to_be_available_and_switch_to_it(
    #         (By.XPATH, "(//iframe[contains(@class, 'demo-frame')])[2]")
    #     )
    # )
    # image = wait.until(
    #     EC.presence_of_element_located((By.XPATH, "//ul[@id='gallery']//img/parent::li"))
    # )
    # trash = driver.find_element(By.ID, "trash")
    # actions = ActionChains(driver)
    # actions.drag_and_drop(image, trash).perform()
    # # Дождаться появления фото в корзине
    # wait.until(
    #     EC.presence_of_element_located((By.CSS_SELECTOR, "#trash li"))
    # )
    # # Проверяем количество фотографий
    trash_images = driver.find_elements(By.CSS_SELECTOR, "#trash li")
    gallery_images = driver.find_elements(By.CSS_SELECTOR, "#gallery li")
    assert len(trash_images) == 1, "Error, no foto!"
    assert len(gallery_images) == 3, "Error, < 3 fotos!"

    driver.switch_to.default_content()
