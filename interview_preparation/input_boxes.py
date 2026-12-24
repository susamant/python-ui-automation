import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
driver.implicitly_wait(5)

elements = driver.find_elements(By.TAG_NAME, "input")
print(len(elements))

element = driver.find_element(By.CSS_SELECTOR, "input[placeholder='First Name']")
element.send_keys("Suman")

element = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Last Name']")
element.send_keys("Samanta")

element = driver.find_element(By.CSS_SELECTOR, "textarea[ng-model='Adress']")
element.send_keys("Bardhaman, West Bengal")
time.sleep(5)

driver.close()