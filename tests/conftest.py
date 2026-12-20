import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1366,900")

    drv = webdriver.Chrome(options=options)
    drv.set_page_load_timeout(20)
    yield drv
    drv.quit()
