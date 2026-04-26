# WHY THIS TEST IS ESSENTIAL:
# Login is the main entry point to the application. If it fails, users cannot access the service.
# Logout is critical for user security and privacy, ensuring sessions are properly terminated.

from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time

# 1. Edge Browser Setup
options = Options()
options.add_argument("-inprivate")
driver = webdriver.Edge(options=options)

# 2. Open Website
driver.get("https://www.saucedemo.com")
time.sleep(2)

# 3. LOGIN PROCESS
driver.find_element(By.ID, "user-name").send_keys("standard_user")
time.sleep(1)
driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(1)
driver.find_element(By.ID, "login-button").click()
time.sleep(2)

# 4. VERIFICATION AND LOGOUT
try:
    # Check if we are on the Products page
    title = driver.find_element(By.CLASS_NAME, "title").text
    if title == "Products":
        print("SUCCESS: Login test passed.")
        time.sleep(2)
        
        # Logout process
        print("Attempting to logout...")
        driver.find_element(By.ID, "react-burger-menu-btn").click()
        time.sleep(2) # Waiting for the menu animation
        
        driver.find_element(By.ID, "logout_sidebar_link").click()

        # Final verification: Check if we are back on the login page
        if driver.find_element(By.ID, "login-button"):
            print("SUCCESS: Logout completed successfully!")

except Exception as e:
    print(f"ERROR: Something went wrong. Details: {e}")

# 5. Cleanup
time.sleep(2)
driver.quit()
