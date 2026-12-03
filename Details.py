from  selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
time.sleep(3)
wait = WebDriverWait(driver, 10)
driver.get("https://authorized-partner.vercel.app/inquiry/abinash%20malla4074")
driver.execute_script("window.scrollBy(0, 300);")

#your Details
full_name = wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@name='name']")))
full_name.send_keys("Abinash Malla")
assert full_name.text == "Abinash Malla"
time.sleep(2)
email = wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@name='email']")))
email.send_keys("abinashm498@gmail.com")
assert email.text == "abinashm498@gmail"
time.sleep(2)
phone = wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@name='phoneNumber']")))
phone.send_keys("9849658392")
assert phone.text == "9849658392"
time.sleep(2)
address = wait.until(EC.element_to_be_clickable((By.XPATH,"//input[@name='address']")))
address.send_keys("Kathmandu")
assert address.text == "Kathmandu"

Next_Button= wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']")))
Next_Button.click()
No = wait.until(EC.element_to_be_clickable((By.XPATH,"//label[normalize-space()='No']")))
No.click()
time.sleep(3)
Not = wait.until(EC.element_to_be_clickable((By.XPATH,"//label[normalize-space()='Not looking to join class']")))
Not.click()
time.sleep(2)
dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "(//select[@aria-hidden='true'])[1]")))
select = Select(dropdown)
select.select_by_visible_text("Bachelors")
time.sleep(4)

year_dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"(//select[@aria-hidden='true'])[2]")))
select = Select(year_dropdown)
select.select_by_visible_text("2025")
assert select.first_selected_option.text == "2025"

time.sleep(3)
type_dropdown = wait.until(EC.presence_of_element_located((By.XPATH, "(//select[@aria-hidden='true'])[3]")))
select = Select(type_dropdown)
select.select_by_visible_text("GPA")
time.sleep(3)

score = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='_r_83_-form-item']")))
score.send_keys("2.98")
time.sleep(3)

click_next_button = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']")))
click_next_button.click()

time.sleep(4)
destination_dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"//select[@aria-hidden='true']")))
select = Select(destination_dropdown)
select.select_by_visible_text("Australia")
assert select.first_selected_option.text == "Australia"
time.sleep(3)


no_button = wait.until(EC.element_to_be_clickable((By.XPATH,"//label[normalize-space()='No']")))
no_button.click()
time.sleep(3)

# msg_box = wait.until(EC.element_to_be_clickable((By.XPATH,"//textarea[@id='_r_ht_-form-item']")))
# msg_box.send_keys("For Testing purpose")
msg_box = wait.until(EC.element_to_be_clickable((By.XPATH,"//label[normalize-space()='Message']/following::textarea[1] | //textarea[1]")))
msg_box.click()
msg_box.clear()
msg_box.send_keys("For Testing purpose")
time.sleep(2)

sub_button = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Submit']")))
sub_button.click()

time.sleep(4)
driver.quit()
