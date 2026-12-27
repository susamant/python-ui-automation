import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/Links")
driver.maximize_window()
driver.implicitly_wait(5)

all_links = driver.find_elements(By.TAG_NAME, "a")

for link in all_links:
    print("Link text: ", link.text)

# Click link by link_text
driver.find_element(By.LINK_TEXT, "Open Testkru in New Tab").click()

# Click by partial link text
driver.find_element(By.PARTIAL_LINK_TEXT, "Homepage").click()

# Total no of links in the page
print("Total no of links: ", len(all_links))

# Click on image link
# driver.find_element(By.ID, "imageLink").click()

time.sleep(3)