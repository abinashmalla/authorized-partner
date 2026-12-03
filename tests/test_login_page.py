from selenium import webdriver

from pages import logout_page
from pages.home_page import MainPage
from pages.logout_page import LogoutPage
import time
import pytest

@pytest.mark.parametrize( "email,password",[
    ("abinashm498@gmail.com","Omabinash@100"),
])
def test_login_page(driver,email,password):

    home_page = MainPage(driver)
    logout = LogoutPage(driver)
    home_page.open_url("https://authorized-partner.vercel.app/")
    driver.maximize_window()
    home_page.click_get_started()

    home_page.enter_email(email)
    home_page.enter_password(password)
    home_page.click_login_button1()
    if "https://authorized-partner.vercel.app/admin/profile" in driver.current_url:
        print("Login successful (Landing on the page)")
    else:
        print("login unsuccessfull")
    # logout.logout_click()

    time.sleep(3)

