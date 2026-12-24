import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

service = Service(executable_path= r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)


driver.get("https://expedia.co.in")
driver.implicitly_wait(5)
driver.maximize_window()

wait = WebDriverWait(driver, 10)
wait.until(EC.element_to_be_clickable(driver.find_element(By.ID, "search_form_product_selector_flights_pictogram"))).click()



element = driver.find_element(By.ID, "origin_select-input")
element.send_keys("Durgapur (RDP-Kazi Nazrul Islam)")


element = driver.find_element(By.ID, "destination_select-input")
element.send_keys("Bengaluru, India (BLR-Kempegowda Intl.)")

element = driver.find_element(By.NAME, "EGDSDateRange-date-selector-trigger")
element.click()

time.sleep(5)
driver.close()
