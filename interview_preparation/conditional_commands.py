import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/TextFields")
time.sleep(2)

print("Title: ", driver.title)

web_element = driver.find_element(By.NAME, "firstName")

print(web_element.is_enabled())
time.sleep(2)

print(web_element.is_displayed())

web_element.send_keys("Suman Kalyan Samanta")
time.sleep(2)

driver.get("https://testkru.com/Elements/RadioButtons")
time.sleep(2)
web_element = driver.find_element(By.CSS_SELECTOR, "input[value = firstSelect1]")
print(web_element.is_selected())

if not web_element.is_selected():
    web_element.click()

driver.close()



