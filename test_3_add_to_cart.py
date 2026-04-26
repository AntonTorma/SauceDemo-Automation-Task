# WHY THIS TEST IS ESSENTIAL:
# Product selection and adding items to the cart is a core business function.
# Without a working cart, customers cannot proceed to purchase, resulting in zero revenue.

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
    # Clicking "Add to cart" for the Sauce Labs Backpack
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    time.sleep(2)

    # 5. VERIFICATION
    # Check if the button text changed to "Remove"
    remove_btn = driver.find_element(By.ID, "remove-sauce-labs-backpack")
    
    # Check if the cart badge shows "1"
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    
    if remove_btn.is_displayed() and badge == "1":
        print("SUCCESS: Add to Cart test passed! Product is in the cart.")
    else:
        print("FAILED: Product was not correctly added to the cart.")

except Exception as e:
    print(f"ERROR: An unexpected error occurred: {e}")

finally:
    # 6. Cleanup
    time.sleep(3)
    driver.quit()
