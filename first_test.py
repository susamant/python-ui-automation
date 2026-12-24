from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Selenium Manager automatically finds Chrome and downloads chromedriver in the background
service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://google.com")
print("Page title:", driver.title)

driver.quit()
