import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://demo.automationtesting.in/Windows.html")
time.sleep(5)
title = driver.title
print("Title: ", title)
current_url = driver.current_url
print("Current URL: ", current_url)

web_element = driver.find_element(By.XPATH, "//*[@id='Tabbed']/a/button")
web_element.click()
time.sleep(2)

driver.close()