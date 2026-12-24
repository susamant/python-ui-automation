import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
driver.implicitly_wait(5)


element_male = driver.find_element(By.CSS_SELECTOR, "input[name='radiooptions'][value='Male']")
if not element_male.is_selected():
    element_male.click()

print("Radiobutton Male selected: ", element_male.is_selected())

element_female = driver.find_element(By.CSS_SELECTOR, "input[name='radiooptions'][value='FeMale']")
print("Radiobutton FeMale selected: ", element_female.is_selected())

if not element_female.is_selected():
    element_female.click()

checkbox1 = driver.find_element(By.ID, "checkbox1")
if not checkbox1.is_selected():
    checkbox1.click()

checkbox2 = driver.find_element(By.ID, "checkbox2")
if not checkbox2.is_selected():
    checkbox2.click()

checkbox3 = driver.find_element(By.ID, "checkbox3")
if not checkbox3.is_selected():
    checkbox3.click()

time.sleep(5)