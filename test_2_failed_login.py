# WHY THIS TEST IS ESSENTIAL:
# This is a security test. It ensures the system correctly denies unauthorized access
# and provides clear error messaging to the user when credentials are incorrect.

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

# 3. LOGIN ATTEMPT WITH INVALID DATA
# Entering correct username but INTENTIONALLY wrong password
driver.find_element(By.ID, "user-name").send_keys("standard_user")
time.sleep(1)
driver.find_element(By.ID, "password").send_keys("wrong_password_123")
time.sleep(1)
driver.find_element(By.ID, "login-button").click()
time.sleep(2)

try:
    # 4. VERIFICATION
    # Locate the error message container using CSS Selector
    error_container = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    
    # Expected error message text
    expected_error = "Username and password do not match any user in this service"
    
    if expected_error in error_container.text:
        print("SUCCESS: Failed Login test passed! System correctly displayed error message.")
    else:
        print(f"FAILED: Unexpected error message displayed: {error_container.text}")

except Exception as e:
    print(f"ERROR: An unexpected error occurred: {e}")

finally:
    # 5. Cleanup
    time.sleep(2)
    driver.quit()
