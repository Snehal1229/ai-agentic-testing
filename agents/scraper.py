from playwright.sync_api import sync_playwright
import re

def scrape_products():

    products = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://automationexercise.com/products")

        page.wait_for_timeout(3000)

        items = page.query_selector_all(".product-image-wrapper")

        for item in items:

            try:
                name = item.query_selector("p").inner_text()

                price_text = item.query_selector("h2").inner_text()

                price = int(re.sub(r"[^0-9]", "", price_text))

                products.append({
                    "name": name,
                    "price": price
                })

            except Exception as e:
                print(e)

        browser.close()

    return products
