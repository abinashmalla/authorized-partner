import os
from pygments.lexers import business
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
driver.get("https://authorized-partner.vercel.app/")
driver.maximize_window()
time.sleep(3)
Click_Log=wait.until(EC.element_to_be_clickable((By.XPATH,"//p[normalize-space()='Login']")))
Click_Log.click()
time.sleep(2)
click_SignUp = wait.until(EC.element_to_be_clickable((By.XPATH,"//a[normalize-space()='Sign Up']")))
click_SignUp.click()
time.sleep(2)
check_agree=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@id='remember']")))
check_agree.click()
time.sleep(1)
continue_btn = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Continue']")))
continue_btn.click()
time.sleep(2)

#Personal Details
first_Name = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='firstName']")))
first_Name.send_keys("Abinash")
assert first_Name.get_attribute("value") == "Abinash"
time.sleep(1)

last_Name = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='lastName']")))
last_Name.send_keys("Malla")
assert last_Name.get_attribute("value") == "Malla", f"Expected 'Malla', got {last_Name.get_attribute('value')} "
time.sleep(1)

email=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='email']")))
email.send_keys("hunterboyabi100@gmail.com")
assert  email.get_attribute("value") == "hunterboyabi100@gmail.com", f"Expected '', got {email.get_attribute('value')} "
time.sleep(1)
phone_no= wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='phoneNumber']")))
phone_no.send_keys("9860658392")
assert phone_no.get_attribute("value") == "9860658392", f"Expected '9860658392', get_attribute('value')"
time.sleep(1)
driver.execute_script("window.scrollBy(0, 500);")

password = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='password']")))
password.send_keys("OmAbinash@100")
assert password.get_attribute("value") == "OmAbinash@100", "Password value mismatch"
time.sleep(1)

Confirm_Password = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='confirmPassword']")))
Confirm_Password.send_keys("OmAbinash@100")
assert Confirm_Password.get_attribute("value") == password.get_attribute("value"), "Confirm password does not match password"
time.sleep(1)

Click_Continue = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']")))
Click_Continue.click()


#Agency Details
agency_name = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='agency_name']")))
agency_name.send_keys("mindrisers")
time.sleep(1)
role_in_agency = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='role_in_agency']")))
role_in_agency.send_keys("QA Teser")
time.sleep(2)
agency_email = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='agency_email']")))
agency_email.send_keys("class@mindrisers.com.np")
time.sleep(2)
agency_website = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='agency_website']")))
agency_website.send_keys("https://www.mindrisers.com")
time.sleep(2)
agency_address = wait.until(EC.presence_of_element_located((By.XPATH,"//input[@name='agency_address']")))
agency_address.send_keys("Kathmandu")
time.sleep(2)

# Step 1: Click the searchable dropdown
dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='combobox'] | //button[@role='combobox']")))
dropdown.click()
# Step 2: Find the search input
search = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search...']")))
# Step 3: Search for Nepal
search.send_keys("Nepal")
# Step 4: Select Nepal
nepal = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[normalize-space()='Nepal' and (@role='option' or self::div or self::li)]")))
nepal.click()
# Step 5: Verify selected value
print("Selected country:", "Nepal")
next1 = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']")))
next1.click()

#Professional Experience
exp_dropdown = wait.until(EC.presence_of_element_located((By.XPATH,"//select[@aria-hidden='true']")))
select = Select(exp_dropdown)
select.select_by_visible_text("1 year")
assert select.first_selected_option.text == "1 year"
time.sleep(2)

students = wait.until(EC.visibility_of_element_located((By.XPATH,"//label[contains(., 'Number of Students Recruited Annually')]/following::input[1]")))
students.clear()
students.send_keys("100")
assert  students.get_attribute("value") == "100"
print("Number validation passed")

focus_area = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[contains(@placeholder, 'Undergraduate admissions')] | //textarea[contains(@placeholder, 'Undergraduate admissions')]")))
#Positive test
focus_area.send_keys("Undergraduate admissions to Canada")
assert  focus_area.get_attribute("value") == \
    "Undergraduate admissions to Canada"
#Negative test: empty field
focus_area.clear()
print("Focus Area field cleared successfully")
time.sleep(2)

success_metrics = wait.until(EC.visibility_of_element_located((By.XPATH,"//label[contains(., 'Success Metrics')]/following::input[1]")))
success_metrics.clear()
success_metrics.send_keys("85")
assert success_metrics.get_attribute("value") == "85"
print("Success Metrics field cleared successfully")
time.sleep(2)

services = ["Career Counseling","Admission Application","Visa Processing","Test Preparation"]
for service in services:
    checkbox = wait.until(EC.presence_of_element_located((By.XPATH,f"//label[contains(normalize-space(), '{service}')]//input[@type='checkbox']")))
    if not checkbox.is_selected():
        checkbox.click()
    assert checkbox.is_selected()
    print(f"PASS: {service}")
next2 = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[normalize-space()='Next']")))
next2.click()

# Verification
Business_no=wait.until(EC.visibility_of_element_located((By.XPATH,"//label[contains(text(),'Business Registration Number')]/following::input[1]")))
Business_no.clear()
Business_no.send_keys("12")
assert Business_no.get_attribute("value") == "12"
time.sleep(2)

dropdown_box = wait.until(EC.element_to_be_clickable((By.XPATH, "//label[contains(., 'Preferred Countries')]/following::div[1]")))
dropdown_box.click()
search_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search...']")))
search_input.clear()
search_input.send_keys("Australia")
option = wait.until(EC.element_to_be_clickable((By.XPATH, f"//*[normalize-space(text())='{'Australia'}']")))
option.click()
time.sleep(2)

option_container = wait.until(EC.element_to_be_clickable((By.XPATH,
                     f"//label[normalize-space()='{'Universities'}'] | "
                     f"//*[normalize-space(text())='{'Universities'}']/ancestor::*[self::label or contains(@class, 'checkbox')][1]")))
inputs = option_container.find_elements(By.XPATH, ".//input[@type='checkbox']")
aria_checked = option_container.get_attribute("aria_checked")
time.sleep(2)



# Upload Files
files_dir = r"C:/Users/DELL/PycharmProjects/authorized-partner.vercel.app/Files"
company_reg_file = os.path.join(files_dir, "abinash .pdf")
edu_cert_1 = os.path.join(files_dir, "bca1.JPG")
edu_cert_2 = os.path.join(files_dir, "bca2.jpeg")
for path in (company_reg_file, edu_cert_1, edu_cert_2):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing file: {path}")
file_inputs = wait.until(EC.presence_of_all_elements_located((By.XPATH,
        "//*[contains(normalize-space(), 'Upload Business documents')]/following::input[@type='file']")))
file_inputs[0].send_keys(company_reg_file)
if len(file_inputs) > 1:
    is_multiple = file_inputs[1].get_attribute("multiple") is not None
    if is_multiple:
        file_inputs[1].send_keys(f"{edu_cert_1}\n{edu_cert_2}")
    else:
        file_inputs[1].send_keys(edu_cert_1)

time.sleep(4)
driver.quit()