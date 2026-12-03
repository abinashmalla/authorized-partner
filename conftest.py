import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
     driver = webdriver.Chrome()
     driver.maximize_window()
     yield driver
     driver.quit()




def test_login(driver):

    wait = WebDriverWait(driver, 15)