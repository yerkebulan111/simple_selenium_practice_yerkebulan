from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SAUCEDEMO_URL = "https://www.saucedemo.com/"


def test_login_and_logout(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(SAUCEDEMO_URL)

    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#user-name"))).send_keys("standard_user")
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, "#login-button").click()

    inventory_title = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".title")))
    assert "Products" in inventory_title.text

    driver.find_element(By.XPATH, "//button[@id='react-burger-menu-btn']").click()
    logout_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@id='logout_sidebar_link']")))
    logout_link.click()

    login_btn = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#login-button")))
    assert login_btn.is_displayed()
