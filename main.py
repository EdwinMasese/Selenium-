import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

os.environ['PATH']  += r"C:\Users\user\Desktop\Selenium 3\selenium"
driver = webdriver.Chrome()
driver.get("https://pbskids.org/games")
driver.implicitly_wait(90)
my_element = driver.find_element(By.CLASS_NAME,'NavButton_title__WG2ZS')
my_element.click()

WebDriverWait(driver, 120).until(
    EC.text_to_be_present_in_element(
        (By.CLASS_NAME, 'NavButton_title__WG2ZS'), # Element filtration
        'GAMES'# The expected text
    )
)











