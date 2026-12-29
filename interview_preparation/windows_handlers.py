import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/Links")
driver.maximize_window()
driver.implicitly_wait(5)

driver.find_element(By.LINK_TEXT, "Open Testkru in New Tab").click()
current_handle = driver.current_window_handle
print("Current window handle: ", current_handle)
window_handles = driver.window_handles


for handle in window_handles:
    print("Window Handler: ", handle)
    driver.switch_to.window(handle)
    print(driver.title)
    if driver.title == "TestKru":
        driver.close()

# if driver.current_url == "https://testkru.com/Elements/Links":
#     driver.close()

time.sleep(5)
# driver.quit()





