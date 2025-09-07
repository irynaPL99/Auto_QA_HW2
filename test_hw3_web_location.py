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
    driver.get("https://itcareerhub.de/ru")
    # Максимизация окна
    driver.maximize_window()
    # Передача драйвера в тест
    yield driver
    # Закрытие браузера
    driver.quit()

# Check for ITCareerHub logo
def test_logo_is_dispayed(driver):
    logo = driver.find_element(By.XPATH, "//img[@imgfield='tn_img_1710153310155']")
    # уникальный атрибут imgfield"
    assert logo.is_displayed(), "ITCareerHub logo is not displayed"

# Check for navigation links
def test_link1_is_dispayed(driver):
    #link1_programms = driver.find_element(By.XPATH, "//a[@data-tooltip-menu-id='1206457736']")
    #link1_programms = driver.find_element(By.LINK_TEXT, "Программы")
    #link1_programms = driver.find_element(By.XPATH, "//a[@href='#submenu:more']")
    #link1_programms = driver.find_element(By.XPATH, "//a[contains(@class,'t794__tm-link') and text()='Программы']")
    link1_programms = driver.find_element(By.CSS_SELECTOR, "a.tn-atom.t794__tm-link[href='#submenu:more']")
    assert link1_programms.is_displayed()

def test_link2_is_dispayed(driver):
    #link2_pay= driver.find_element(By.XPATH, "//div[@id='1754487411320']//a[contains(text(), 'Способы оплаты')]")
    link2_pay = driver.find_element(By.XPATH, "//*[@id='rec1206453786']/div/div/div[8]/a")
    assert link2_pay.is_displayed()

def test_link3_is_dispayed(driver):
    #link3_news = driver.find_element(By.XPATH, "//div[@id='1754487411331']//a[text()='Новости']")
    link3_news = driver.find_element(By.XPATH, "//*[@id='rec1206453786']/div/div/div[5]/a")
    assert link3_news.is_displayed()

def test_link4_is_dispayed(driver):
    #link4_about = driver.find_element(By.XPATH, "//*[@id='rec1206453786']/div/div/div[4]/a")
    link4_about = driver.find_element(By.XPATH, "(//a[text()='О нас'])[1]")
    assert link4_about.is_displayed()

def test_link5_is_dispayed(driver):
    #link5_reviews = driver.find_element(By.XPATH, "(//a[@href='/reviews'])[1]")
    #link5_reviews = driver.find_element(By.XPATH, "(//a[@href='/reviews' and @target='_blank'])[1]")
    #link5_reviews = driver.find_element(By.XPATH, "//*[@id='rec1206453786']/div/div/div[3]/a")
    #link5_reviews = driver.find_element(By.XPATH, "//div[@class ='t396__elem']//a[@href='/reviews']")
    link5_reviews = driver.find_element(By.CSS_SELECTOR, "a.tn-atom[href='/reviews']:nth-of-type(1)")
    #link5_reviews = (WebDriverWait(driver, 10).until
    #    (EC.visibility_of_element_located
    #     ((By.XPATH, "(//a[@href='/reviews' and @target='_blank'])[1]"))
    #))
    assert link5_reviews.is_displayed()
    #try:
    #    link5_reviews = WebDriverWait(driver, 10).until(
    #        EC.visibility_of_element_located
    #        ((By.XPATH, "(//a[@href='/reviews' and @target='_blank'])[1]"))
    #   )
    #    print("Элемент найден:", link5_reviews.is_displayed())
    #    driver.execute_script("arguments[0].scrollIntoView(true);", link5_reviews)
    #    assert link5_reviews.is_displayed()
    #except Exception as e:
    #    print(f"Ошибка: {e}")

def test_button_ru_is_dispayed(driver):
    #button_ru = driver.find_element(By.XPATH, "//a[contains(@href, '/ru')]")
    #button_ru = driver.find_element(By.XPATH, "//a[@href='/ru']")
    #button_ru = driver.find_element(By.PARTIAL_LINK_TEXT, "ru")
    #button_ru = driver.find_element(By.LINK_TEXT, "ru")
    #button_ru = driver.find_element(By.XPATH, "//a[@class='tn-atom' and text()='ru']")
    button_ru = driver.find_element(By.CSS_SELECTOR, "a.tn-atom[href='/ru']")
    assert button_ru.is_displayed()

def test_button_de_is_dispayed(driver):
    #button_de = driver.find_element(By.XPATH, "//a[contains(@href, '/de')]")
    #button_de = driver.find_element(By.XPATH, "//a[(@href, '/de')]")
    button_de = driver.find_element(By.LINK_TEXT, "de")
    assert button_de.is_displayed()

# Кликнуть по иконке с телефонной трубкой
# Проверить, что текст “Если вы не дозвонились, заполните форму на сайте.
# Мы свяжемся с вами” отображается.
def test_button_phone(driver):
    phone_icon = driver.find_element(By.CSS_SELECTOR, "img.tn-atom__img[imgfield='tn_img_1710153310161']")
    # driver.find_element(By.XPATH, "//img[contains(@src,'Group_3800.svg')]")
    phone_icon.click()
    expected_text = "Если вы не дозвонились, заполните форму на сайте. Мы свяжемся с вами"
    # Если условие выполнится раньше чем через 10 сек — код идёт дальше.
    # Если нет — выбросится ошибка TimeoutException.
    text_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, f"//*[contains(text(), '{expected_text}')]"))
    )
    assert expected_text in text_element.text