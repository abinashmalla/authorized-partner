import time
from selenium.webdriver.common.by import By

class LogoutPage:
    def __init__(self, driver):
       self.driver = driver
       self.click_abi= (By.XPATH,"(//span[normalize-space()='abinash'])[1]")
       self.click_logout = (By.XPATH,"//div[contains(text(),'Logout')]")

    def logout_click(self):
        self.driver.find_element(*self.click_abi).click()
        time.sleep(3)
        self.driver.find_element(*self.click_logout).click()
        time.sleep(3)