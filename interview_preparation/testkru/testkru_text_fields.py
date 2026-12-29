# Practice from testkru.com
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service(executable_path=r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/TextFields")
driver.maximize_window()

# First name without placeholder
textbox1 = driver.find_element(By.ID, "firstName")
textbox1.send_keys("Suman")

# Last name with placeholder
textbox2 = driver.find_element(By.CSS_SELECTOR, "input[placeholder='Enter your last name...']")
textbox2.send_keys("Samanta")

# A textarea field
wait = WebDriverWait(driver,10)
wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "textarea.pt-1.pb-1.pr-2.pl-2")))

textarea = driver.find_element(By.CSS_SELECTOR, "textarea.pt-1.pb-1.pr-2.pl-2")
textarea.send_keys("My name is Suman Kalyan Samanta \n\n My wife name is Rituparna Dey \n\n I live in Sodepur")

# An uneditable field
uneditable_textbox = wait.until(EC.element_to_be_clickable((By.ID, "uneditable")))
is_readonly = uneditable_textbox.get_attribute("readonly")
text = uneditable_textbox.get_attribute("value")

print("Is this textbox readonly: ", is_readonly)
print("Textbox Value: ", text)

# A disabled field
disabled_field = wait.until(EC.visibility_of_element_located((By.ID, "disabledField")))
is_disabled = disabled_field.get_attribute("disabled")
text = uneditable_textbox.get_attribute("value")

print("Is this textbox disabled: ", is_disabled)
print("Disabled Textbox Value: ", text)


# Duplicated First Name Field
wait.until(EC.element_to_be_clickable((By.ID, "firstName")))
duplicate_text_fields = driver.find_elements(By.ID, "firstName")
duplicate_field = duplicate_text_fields[1]
duplicate_field.send_keys("Kalyan")

# Scroll to the duplicate_text_field
ActionChains(driver).scroll_to_element(duplicate_field).perform()


# Field with hidden visibility
hidden_textbox = wait.until(EC.presence_of_element_located((By.ID, "invisibleField")))

hidden_textbox_name = hidden_textbox.get_attribute("name")

print("Name of the hidden textbox: ", hidden_textbox_name)


# Prefilled Textbox
prefilled_textbox = wait.until(EC.element_to_be_clickable((By.NAME, "preFilledTextField")))
prefilled_textbox.clear()
prefilled_textbox.send_keys("Rituparna Dey")

print("End of the Page. Thank you...")
time.sleep(3)
driver.close()
