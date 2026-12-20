from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PRODUCTS_URL = "https://www.automationexercise.com/products"


def test_search_products(driver):
    wait = WebDriverWait(driver, 15)
    driver.get(PRODUCTS_URL)

    search_input = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#search_product")))
    search_input.clear()
    search_input.send_keys("t-shirt")

    driver.find_element(By.XPATH, "//button[@id='submit_search']").click()

    heading = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(.,'Searched Products')]"))
    )
    assert "SEARCHED PRODUCTS" in heading.text.upper()

    cards = driver.find_elements(By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    assert len(cards) > 0
