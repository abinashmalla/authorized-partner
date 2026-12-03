import time
from selenium.webdriver.common.by import By



class MainPage:
    def __init__(self, driver):
       self.driver = driver
       self.click_login = (By.XPATH,"(//a[contains(@class,'px-4 flex items-center gap-2')])[1]")
       self.get_started = (By.XPATH, "//button[@class='inline-flex items-center justify-center gap-2 whitespace-nowrap text-sm font-medium focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0 w-full bg-primary text-white rounded primary-btn transition-all h-[40px] py-[14px] lg:min-h-[44px] px-4']")
       self.go_to_login1 = (By.XPATH,"(//*[name()='svg'][contains(@class,'lucide lucide-chevron-left h-5 w-5 pr-1')])[1]")
       self.checkbox = (By.XPATH,"//button[@id='remember']")
       self.continue_button = (By.XPATH,"//button[@class='inline-flex items-center justify-center gap-2 whitespace-nowrap text-sm font-medium focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0 bg-primary text-white rounded primary-btn transition-all h-[40px] px-4 py-[14px] lg:min-h-[44px] w-full false']")
       self.go_to_login = (By.XPATH,"(//*[name()='svg'][@class='lucide lucide-chevron-left h-5 w-5 pr-1'])[1]")
       self.email = (By.XPATH,"//input[@id='email']")
       self.password = (By.XPATH,"//input[@id='password']")
       self.click_login_button = (By.XPATH,"//button[@type='submit']")

    def open_url(self, url):
        self.driver.get(url)
        time.sleep(1)

    def click_get_started(self):
         self.driver.find_element(*self.get_started).click()
         time.sleep(2)
         self.driver.find_element(*self.go_to_login1).click()
         time.sleep(2)
         # self.driver.find_element(*self.checkbox).click()
         # time.sleep(2)
         # self.driver.find_element(*self.continue_button).click()
         # time.sleep(2)
         # self.driver.find_element(*self.go_to_login).click()
         # time.sleep(2)

    def click_login(self):
        self.driver.find_element(*self.click_login).click()

    def enter_email(self, email):
        self.driver.find_element(*self.email).send_keys(email)
        time.sleep(2)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)
        time.sleep(2)

    def click_login_button1(self):
        self.driver.find_element(*self.click_login_button).click()
        time.sleep(4)