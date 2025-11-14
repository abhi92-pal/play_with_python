from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
# from webdriver_manager.chrome import ChromeDriverManager

# CONFIG
LOGIN_URL = "https://app.amritfoodproduct.in/login"
TARGET_URL = "https://app.amritfoodproduct.in/purchase-orders"
USERNAME = "paramesh.mishra@gmail.com"
PASSWORD = "12345678"

# UPDATE THESE SELECTORS
USERNAME_SELECTOR = "input[name='email']"
PASSWORD_SELECTOR = "input[name='password']"
LOGIN_BUTTON_SELECTOR = "button[type='submit']"

# Start Selenium
# driver = webdriver.Chrome(ChromeDriverManager().install())
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Step 1: Open login page
driver.get(LOGIN_URL)
time.sleep(2)

# Step 2: Login
driver.find_element(By.CSS_SELECTOR, USERNAME_SELECTOR).send_keys(USERNAME)
driver.find_element(By.CSS_SELECTOR, PASSWORD_SELECTOR).send_keys(PASSWORD)
driver.find_element(By.CSS_SELECTOR, LOGIN_BUTTON_SELECTOR).click()
time.sleep(2)

# Tracking Loop
last_row = None

while True:
    driver.get(TARGET_URL)
    time.sleep(2)

    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")

    tables = soup.find_all("table")
    print("Total tables found:", len(tables))
    # table = soup.find("table")  # change if needed
    table = tables[0]  # change if needed
    # first_row = table.find("tr")

    # Get all rows
    rows = table.find_all("tr")

    # Print 1st row
    if len(rows) >= 1:
        row1 = [c.get_text(strip=True) for c in rows[0].find_all(["td", "th"])]
        print("Row 1:", row1)

    # Print 2nd row
    if len(rows) >= 2:
        row2 = [c.get_text(strip=True) for c in rows[1].find_all(["td", "th"])]
        print("Row 2:", row2)
    else:
        print("Second row not found!")

    # cells = tuple(td.get_text(strip=True) for td in first_row.find_all("td"))
    # cells = [c.get_text(strip=True) for c in first_row.find_all(["td", "th"])]

    # print("First row:", cells)

    # if cells != last_row:
    #     print("Updated:", cells)
        
    #     last_row = cells

    time.sleep(30)  # check every 30 sec
