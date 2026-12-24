import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://demo.automationtesting.in/Register.html")

# time.sleep(5)
driver.implicitly_wait(5)

element = driver.find_element(By.CSS_SELECTOR, "input[placeholder='First Name'")
element.send_keys("Suman")

element = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Last Name'")
element.send_keys("Samanta")

assert "Register" in driver.title
print("Title: ", driver.title)

driver.close()