from selenium.webdriver.common.by import By

def return_a_num(browser):
    return browser.find_element(By.ID, 'input_value')

def click_to_submite(browser):
    browser.find_element(By.ID, 'solve').click()
