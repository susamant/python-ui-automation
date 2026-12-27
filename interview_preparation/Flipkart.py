import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.flipkart.com/")
driver.maximize_window()
driver.implicitly_wait(5)

element = driver.find_element(By.CLASS_NAME, "b3wTlE")
element.click()

element = driver.find_element(By.LINK_TEXT, "Appliances")
element.click()

element = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Search for Products, Brands and More'")
element.send_keys("iphone 18")

time.sleep(5)
