from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# User Login
USERNAME = "your_username"
PASSWORD = "your_password"

# Chrome Setup
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Open Instagram
driver.get("https://www.instagram.com/")
wait = WebDriverWait(driver, 20)
time.sleep(5)

# Login
username_input = driver.find_element(By.NAME, "username")
password_input = driver.find_element(By.NAME, "password")

username_input.send_keys(USERNAME)
password_input.send_keys(PASSWORD)
time.sleep(2)
password_input.send_keys(Keys.ENTER)
time.sleep(2)

# Go directly to inbox
driver.get("https://www.instagram.com/direct/inbox/")

# Handle "Turn on Notifications" popup if it appears
try:
    not_now = wait.until(EC.element_to_be_clickable((
        By.XPATH,
        "//button[text()='Not Now' or text()='Close']"
    )))
    not_now.click()
except:
    pass

# Wait until DM list loads (left panel)
wait.until(EC.presence_of_element_located((
    By.XPATH,
    "//div[@role='dialog'] | //div[contains(@class,'x1n2onr6')]"
)))

print("✅ Inbox loaded successfully")

# soon
