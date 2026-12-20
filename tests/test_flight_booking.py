from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

BLAZEDEMO_URL = "https://blazedemo.com/"

def test_book_flight_with_title_checkpoints(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(BLAZEDEMO_URL)

    
    assert "BlazeDemo" in driver.title

    
    from_select = Select(wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "select[name='fromPort']"))))
    to_select = Select(driver.find_element(By.CSS_SELECTOR, "select[name='toPort']"))
    from_select.select_by_visible_text("Boston")
    to_select.select_by_visible_text("London")

    driver.find_element(By.XPATH, "//input[@type='submit' and @value='Find Flights']").click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "(//table//input[@type='submit'])[1]"))).click()

    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#inputName"))).send_keys("Yerkebulan Test")
    driver.find_element(By.CSS_SELECTOR, "#address").send_keys("Mangilik El 55")
    driver.find_element(By.CSS_SELECTOR, "#city").send_keys("Astana")
    driver.find_element(By.CSS_SELECTOR, "#state").send_keys("KZ")
    driver.find_element(By.CSS_SELECTOR, "#zipCode").send_keys("010000")
    driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    confirmation = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[contains(.,'Thank you')]")))
    assert "Confirmation" in driver.title
    assert "Thank you for your purchase today!" in confirmation.text
