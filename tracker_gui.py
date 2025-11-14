import tkinter as tk
from tkinter import ttk
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import threading
import time

# ------------------ CONFIG ------------------
LOGIN_URL = "https://app.amritfoodproduct.in/login"
TARGET_URL = "https://app.amritfoodproduct.in/purchase-orders"
USERNAME = "paramesh.mishra@gmail.com"
PASSWORD = "12345678"

USERNAME_SELECTOR = "input[name='email']"
PASSWORD_SELECTOR = "input[name='password']"
LOGIN_BUTTON_SELECTOR = "button[type='submit']"
# ---------------------------------------------

class TrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AroTracker - Table Monitor")
        self.root.geometry("600x400")

        # UI Layout
        self.title_label = tk.Label(root, text="AroTracker - HTML Table Tracking", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=15)

        self.status_label = tk.Label(root, text="Status: Idle", font=("Arial", 12))
        self.status_label.pack(pady=5)

        self.row1_label = tk.Label(root, text="Row 1: ", font=("Arial", 12))
        self.row1_label.pack(pady=5)

        self.row2_label = tk.Label(root, text="Row 2: ", font=("Arial", 12))
        self.row2_label.pack(pady=5)

        self.start_button = ttk.Button(root, text="Start Tracking", command=self.start_tracking_thread)
        self.start_button.pack(pady=20)

        self.running = False

    def start_tracking_thread(self):
        thread = threading.Thread(target=self.start_tracking)
        thread.daemon = True
        thread.start()

    def start_tracking(self):
        self.running = True
        self.status_label.config(text="Status: Starting browser...")

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)

        # Login
        driver.get(LOGIN_URL)
        time.sleep(2)

        driver.find_element(By.CSS_SELECTOR, USERNAME_SELECTOR).send_keys(USERNAME)
        driver.find_element(By.CSS_SELECTOR, PASSWORD_SELECTOR).send_keys(PASSWORD)
        driver.find_element(By.CSS_SELECTOR, LOGIN_BUTTON_SELECTOR).click()

        time.sleep(3)
        self.status_label.config(text="Status: Logged in. Tracking started...")

        last_row1 = None
        last_row2 = None

        while self.running:
            try:
                driver.get(TARGET_URL)

                WebDriverWait(driver, 20).until(
                    EC.presence_of_element_located((By.TAG_NAME, "table"))
                )

                html = driver.page_source
                soup = BeautifulSoup(html, "html.parser")

                tables = soup.find_all("table")
                table = tables[0]  # first table

                rows = table.find_all("tr")

                row1 = [c.get_text(strip=True) for c in rows[0].find_all(["td", "th"])]
                row2 = [c.get_text(strip=True) for c in rows[1].find_all(["td", "th"])] if len(rows) > 1 else []

                # Update GUI only when data changes
                if row1 != last_row1:
                    self.row1_label.config(text=f"Row 1: {row1}")
                    last_row1 = row1

                if row2 != last_row2:
                    self.row2_label.config(text=f"Row 2: {row2}")
                    last_row2 = row2

            except Exception as e:
                self.status_label.config(text=f"Error: {e}")

            time.sleep(30)  # Auto-refresh every 30 sec


# ----------------- RUN APP --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = TrackerApp(root)
    root.mainloop()
