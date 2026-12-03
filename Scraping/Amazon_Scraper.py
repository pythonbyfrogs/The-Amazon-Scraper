import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from functions import initialize_browser


# scraping() function makes all scraping hard work and returns what really matters for main.py
def scraping(browser, search, amazon_url):

    driver = initialize_browser(browser)

    # Product Lists
    Product_names = []
    Product_wholeprices = []
    Product_fractionprices = []
    Product_prices = []

    try:
        for page in range(1, 6):
            url = f"{amazon_url}/s?k={search}&page={page}"
            driver.get(url)
            print(f"Scraping: {url}")

            # Names
            names = driver.find_elements(
                By.CSS_SELECTOR,
                "h2.a-size-base-plus.a-spacing-none.a-color-base.a-text-normal, "
                "h2.a-size-medium.a-spacing-none.a-color-base.a-text-normal"
            )

            # Whole Prices
            wholeprices = driver.find_elements(
                By.CLASS_NAME, "a-price-whole"
            )

            # Fraction Prices
            fractionprices = driver.find_elements(
                By.CLASS_NAME, "a-price-fraction"
            )

            # Product names
            Product_names.extend([element.text for element in names])

            # Product prices
            for i in range(len(names)):
                if i < len(wholeprices) and i < len(fractionprices):
                    whole = wholeprices[i].text.strip()
                    fraction = fractionprices[i].text.strip()

                    if whole and fraction:
                        price = whole + "," + fraction
                    else:
                        price = "N/A"
                else:
                    price = "N/A"

                Product_prices.append(price)
    
    finally:
        driver.quit()
    
    return Product_names, Product_prices