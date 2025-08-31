from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from seleniumbase import Driver
import time


driver = Driver(uc=True)
url = 'https://orteil.dashnet.org/cookieclicker/'
driver.uc_open_with_reconnect(url, 10)

WebDriverWait(driver, 5).until (
    EC.presence_of_element_located((By.XPATH, '//*[@id="langSelect-EN"]'))
)

lang_button = driver.find_element(By.XPATH, '//*[@id="langSelect-EN"]')
lang_button.click()

print('Idioma selecionado')

print('\nCaptcha resolvido')

WebDriverWait(driver, 30).until (
    EC.presence_of_element_located((By.XPATH, '//*[@id="bigCookie"]'))
)

button = driver.find_element(By.XPATH, '//*[@id="bigCookie"]')

while True:
    button.click()
    cookies_count = driver.find_element(By.ID, 'cookies').text
    print(cookies_count)
    time.sleep(0.1)