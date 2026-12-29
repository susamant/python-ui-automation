import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service(executable_path = r"C:\repo\webdriver\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://testkru.com/Elements/Tables")
driver.maximize_window()
driver.implicitly_wait(5)


table = driver.find_element(By.ID, "employeeTable")

rows = table.find_elements(By.TAG_NAME, "tr")

# print("Name      Age      Department      Salary")
for row in rows:
    cols = row.find_elements(By.TAG_NAME, "td")
    for col in cols:
        print(col.text, end="  ")
    print()
print("\n\n\n\n")
for i in range(0,len(rows)):
    cols = rows[i].find_elements(By.TAG_NAME, "td")
    for j in range(0, len(cols)):
        print(cols[j].text, end="  ")
        if cols[j].text == "$85,000":
            print("Found name: ", cols[j-3].text)
    print()


# Another way to get the table if you have multiple table in the same page
tables = driver.find_elements(By.TAG_NAME, "table")
rows = tables[0].find_elements(By.TAG_NAME, "tr")

# get table data from their XPATH
rows = len(driver.find_elements(By.XPATH, "/html/body/div/div/div/div[1]/table/tbody/tr"))
cols = len(driver.find_elements(By.XPATH, "/html/body/div/div/div/div[1]/table/thead/tr[1]/th"))
print(rows)
print(cols)

for i in range(1,rows+1):
    for j in range(1,cols+1):
        value = driver.find_element(By.XPATH, "/html/body/div/div/div/div[1]/table/tbody/tr["+str(i)+"]/td["+str(j)+"]").text
        print(value, end=" ")
    print()



# Dynamic web tables

# Adding data into dynamic web tables first
driver.find_element(By.ID, "newName").send_keys("Suman")
driver.find_element(By.ID, "newAge").send_keys("38")
driver.find_element(By.ID, "newCity").send_keys("Kolkata")
driver.find_element(By.ID, "addRowBtn").click()


driver.find_element(By.ID, "newName").send_keys("Kalyan")
driver.find_element(By.ID, "newAge").send_keys("38")
driver.find_element(By.ID, "newCity").send_keys("Bangalore")
driver.find_element(By.ID, "addRowBtn").click()

driver.find_element(By.ID, "newName").send_keys("Samanta")
driver.find_element(By.ID, "newAge").send_keys("38")
driver.find_element(By.ID, "newCity").send_keys("Bardhaman")
driver.find_element(By.ID, "addRowBtn").click()

# Get the table data now, it should show 5 records now
table = driver.find_element(By.ID, "dynamicTable")
rows = table.find_elements(By.TAG_NAME, "tr")

for row in rows:
    cols = row.find_elements(By.TAG_NAME, "td")
    for col in cols:
        print(col.text, end="  ")
    print()
print("\n\n\n\n")
for i in range(0,len(rows)):
    cols = rows[i].find_elements(By.TAG_NAME, "td")
    for j in range(0, len(cols)):
        print(cols[j].text, end="  ")
        if cols[j].text == "$85,000":
            print("Found name: ", cols[j-3].text)
    print()