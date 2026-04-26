# WHY THIS TEST IS ESSENTIAL:
# The checkout process is the "money-making" path. Any failure here directly 
# prevents sales and causes immediate financial loss for the company.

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

try:   
    # 3. LOGIN PROCESS
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    time.sleep(1)
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(1)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # 4. ADD PRODUCT TO CART
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(2)

    # 5. GO TO CART
    # Click on the shopping cart icon (top right)
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(2)

    # 6. PROCEED TO CHECKOUT
    driver.find_element(By.ID, "checkout").click()
    time.sleep(2)

    # 7. FILL CUSTOMER INFORMATION
    driver.find_element(By.ID, "first-name").send_keys("Anton")
    time.sleep(1)
    driver.find_element(By.ID, "last-name").send_keys("Tester")
    time.sleep(1)
    driver.find_element(By.ID, "postal-code").send_keys("81101")
    time.sleep(1)
    driver.find_element(By.ID, "continue").click()
    time.sleep(2)

    # 8. FINISH ORDER
    driver.find_element(By.ID, "finish").click()
    time.sleep(2)

    # 9. VERIFICATION
    # Check if the success message is displayed
    success_text = driver.find_element(By.CLASS_NAME, "complete-header").text
    if "Thank you for your order" in success_text:
        print("SUCCESS: Checkout process completed successfully!")
    else:
        print("FAILED: Order confirmation message not found.")

except Exception as e:
    print(f"ERROR: An error occurred during checkout: {e}")

finally:
    # 10. Cleanup
    time.sleep(3)
    driver.quit()
