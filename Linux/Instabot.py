from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import datetime
import json
import os

#User Credential
USERNAME = "your_username"
PASSWORD = "your_password"

# Setup Firefox WebDriver
gecko_path = "/snap/bin/geckodriver" #replace this by searching 'Which Firefox".
service = Service(gecko_path)
driver = webdriver.Firefox(service=service)

# Open Instagram login
driver.get("https://www.instagram.com/accounts/login/")
wait = WebDriverWait(driver, 20)

# Log in
username_input = wait.until(EC.presence_of_element_located((By.NAME, "username")))
password_input = driver.find_element(By.NAME, "password")
username_input.send_keys("USERNAME") 
password_input.send_keys("PASSWORD")  
time.sleep(2)
password_input.send_keys(Keys.ENTER)

# Go to DMs
driver.get("https://www.instagram.com/direct/inbox/")
not_now = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(text(), 'Not Now')] | //button[contains(text(), 'Close')]")
))
not_now.click()
time.sleep(3)  # give DM list some time to load

# Wait for DMs to load
wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/direct/inbox/')]")))

dm = driver.find_element(By.XPATH, " Xpath of your gc").click()

'''
The Greetings part is not tested,if you want to try it test it by youeslf.

'''
# --- Greetings --- 
greetings = [
    "Hey {user}! 👋",
    "Hello {user}, nice to see you! 😄",
    "Hi {user}! How’s it going? 🖐️",
    "Welcome {user}! 🎉"
]

# --- Track greeted users ---
GREETED_FILE = "greeted.json"

# Load greeted users if file exists
if os.path.exists(GREETED_FILE):
    with open(GREETED_FILE, "r") as f:
        greeted_today = json.load(f)
else:
    greeted_today = {"date": str(datetime.date.today()), "users": []}

def reset_if_new_day():
    today = str(datetime.date.today())
    if greeted_today.get("date") != today:
        greeted_today["date"] = today
        greeted_today["users"] = []
        save_greeted()

def save_greeted():
    with open(GREETED_FILE, "w") as f:
        json.dump(greeted_today, f)

while True:
    reset_if_new_day()
    
    # Get all messages
    messages = driver.find_elements(By.XPATH, 'Xpath of your message' )  # replace with your chat's message container
    
    for msg in messages:
        try:
            user = msg.find_element(By.XPATH, 'Xpath of username class').text  # replace with actual username class
            if user in greeted_today:
                continue  # already greeted today
            
            # Send random greeting
            greeting = random.choice(greetings).format(user=user)
            message_box = wait.until(EC.presence_of_element_located((By.TAG_NAME, "textarea")))
            message_box.send_keys(greeting)
            time.sleep(1)
            message_box.send_keys(Keys.ENTER)
            
            greeted_today[user] = True  # mark as greeted
            
        except:
            continue

    time.sleep(2)  # check every 2 seconds
    
# soon
