import pytest
from utils.driver_factory import get_driver
from pages.home_page import MainPage
import time

@pytest.mark.parametrize( "email,password",[
    ("abinashm498@gmail","Omabinash@100")
])
@pytest.mark.parametrize("browser", ["chrome", "firefox","ChromiumEdge"])
@pytest.mark.smoke
def test_login(browser, email, password):
    driver = get_driver(browser)
    home_page = MainPage(driver)

    home_page.open_url("https://authorized-partner.vercel.app/")
    driver.maximize_window()
    home_page.click_get_started()

    home_page.enter_email(email)
    home_page.enter_password(password)
    home_page.click_login_button1()

    time.sleep(3)