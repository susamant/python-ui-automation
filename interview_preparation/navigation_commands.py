import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.get("https://demo.automationtesting.in/Windows.html")
time.sleep(5)
print("Title: ", driver.title)
driver.get("https://www.selenium.dev/")
time.sleep(2)
print("Title: ", driver.title)

driver.back()
time.sleep(2)
print("Title: ", driver.title)

driver.forward()
time.sleep(2)
print("Title: ", driver.title)


driver.close()
