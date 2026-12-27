import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Interactions/Frames")
driver.maximize_window()
driver.implicitly_wait(5)


# Single frame
driver.switch_to.frame("singleFrame")
element = driver.find_element(By.TAG_NAME, "h1")
print("Text of <h1> tag: ", element.text)


# Nested Frame
driver.switch_to.default_content()
driver.switch_to.frame("frame2")
element = driver.find_element(By.TAG_NAME, "h2")
print("Text of <h2> tag: ", element.text)

# Switch to child frame
driver.switch_to.frame(0)
element = driver.find_element(By.TAG_NAME, "h3")
print("Text of <h3> tag: ", element.text)


# Duplicate Single frame
driver.switch_to.default_content()
frames = driver.find_elements(By.ID, "frame1")
driver.switch_to.frame(frames[1])
element = driver.find_element(By.TAG_NAME, "h1")
print("Text of <h1> tag: ", element.text)


time.sleep(3)