import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Interactions/Alerts")
driver.maximize_window()
driver.implicitly_wait(5)

# Simple Alert
element = driver.find_element(By.CLASS_NAME, "btn.btn-warning")
element.click()

time.sleep(2)
driver.switch_to.alert.accept()

# Confirm alert
element = driver.find_element(By.XPATH, "//button[text()='Show Confirm']")
element.click()

time.sleep(2)

driver.switch_to.alert.dismiss()


# Prompt Alert
element = driver.find_element(By.XPATH, "//button[text()='Show Prompt']")
element.click()
wait = WebDriverWait(driver,10)
alert = wait.until(EC.alert_is_present())
alert.send_keys("Suman")
time.sleep(2)
driver.switch_to.alert.accept()
time.sleep(2)


time.sleep(5)


