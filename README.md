# SauceDemo Frontend Automation Task

This repository contains automated test cases for the [SauceDemo](https://www.saucedemo.com/) website. The goal of this project is to demonstrate frontend testing skills using Python and Selenium.

## Tech Stack
- **Language:** Python 3.14+
- **Tool:** Selenium WebDriver
- **Browser:** Microsoft Edge

## Implemented Test Cases
The project includes 4 essential test cases:
1. **Login/Logout**: Verifies the main entry point and security.
2. **Failed Login**: Validates security and error messaging for incorrect credentials.
3. **Add to Cart**: Ensures core business logic (product selection) works.
4. **Checkout Process**: Tests the complete "money-making" path from cart to order confirmation.

*Note: Each file contains a detailed description of why the specific functionality is essential.*

## Installation & Setup
To run these tests locally, ensure you have Python installed and then install Selenium:

```bash
pip install selenium
```

## How to Run
Open your terminal in the project directory and execute the tests individually:

```bash
python test_1_login_logout.py
python test_2_failed_login.py
python test_3_add_to_cart.py
python test_4_checkout.py
```

## Contact
Candidate: [Anton Torma]