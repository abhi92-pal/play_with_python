from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
# from webdriver_manager.chrome import ChromeDriverManager

# CONFIG
LOGIN_URL = "https://www.trxade.com/market/login"
TARGET_URL = "https://www.trxade.com/market/search?searchLabel=&searchTerm=16714049602&catCode=All&NDCSpecific=false&page=1"
USERNAME = "Bj8788309"
PASSWORD = "abey@360"

# UPDATE THESE SELECTORS
USERNAME_SELECTOR = "input[id='username']"
PASSWORD_SELECTOR = "input[id='password']"
LOGIN_BUTTON_SELECTOR = "input[type='submit']"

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

for ndc in ["16714049602", "43598097710", "00781729685", "72578013316"]:
# while True:
    TARGET_URL = f"https://www.trxade.com/market/search?searchLabel=&searchTerm={ndc}&catCode=All&NDCSpecific=false&page=1"
    driver.get(TARGET_URL)
    time.sleep(4)

    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")

    # tables = soup.find_all("table")
    # print("Total tables found:", len(tables))
    # # table = soup.find("table")  # change if needed
    # table = tables[0]  # change if needed
    table = soup.find("table", {"id": "pn_id_1-table"})
    tbody = table.find("tbody")

    # filter: only TRs that contain TDs (i.e., real product rows)
    product_rows = [tr for tr in tbody.find_all("tr") if tr.find("td")]

    # Now you can safely access row 1 and row 2
    row1 = [td.get_text(strip=True) for td in product_rows[0].find_all("td")]
    row2 = [td.get_text(strip=True) for td in product_rows[1].find_all("td")]

    print("Row 1:", row1)
    print("Row 2:", row2)

    # cells = tuple(td.get_text(strip=True) for td in first_row.find_all("td"))
    # cells = [c.get_text(strip=True) for c in first_row.find_all(["td", "th"])]

    # print("First row:", cells)

    # if cells != last_row:
    #     print("Updated:", cells)
        
    #     last_row = cells

    time.sleep(10)  # check every 30 sec
