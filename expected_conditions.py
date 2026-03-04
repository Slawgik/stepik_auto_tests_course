from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from calculate import calc
from find_elements_func import return_a_num, click_to_submite

# Задание: ждем нужный текст на странице - 2.4 Настройка ожиданий
browser = webdriver.Chrome()
try:
    browser.get("http://suninjuly.github.io/explicit_wait2.html")
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )
    browser.find_element(By.ID, "book").click()
    res = calc(return_a_num(browser).text)
    browser.find_element(By.ID, "answer").send_keys(res)
    click_to_submite(browser)
    print(browser.switch_to.alert.text)
finally:
    browser.quit()
