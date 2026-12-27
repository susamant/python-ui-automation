import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select



service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/Dropdowns")
driver.maximize_window()
driver.implicitly_wait(2)

element = driver.find_element(By.ID, "singleSelect")
drp = Select(element)

# Select by visible text
drp.select_by_visible_text("Java")

# # Select by value
drp.select_by_value("python")

# Select by Index
drp.select_by_index(3)

# Get all the options
all_options = drp.options
for option in all_options:
    print("Options text: ", option.text)

# Get option count
print("Total no of options: ", len(all_options))
time.sleep(2)



