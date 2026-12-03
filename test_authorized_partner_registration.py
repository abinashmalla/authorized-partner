import os
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://authorized-partner.vercel.app/"
EMAIL = os.getenv("PARTNER_EMAIL", "abinashm498@gmail.com")
PASSWORD = os.getenv("PARTNER_PASSWORD")
FILE_1 = Path(r"C:\Users\DELL\PycharmProjects\authorized-partner.vercel.app\Files\abinash.pdf")
FILE_2 = Path(r"C:\Users\DELL\PycharmProjects\authorized-partner.vercel.app\Files\bca1.JPG")

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-notifications")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

def click_element(locator):
    element = wait.until(EC.element_to_be_clickable(locator))
    element.click()
    return element

def fill_field(locator, value):
    element = wait.until(EC.visibility_of_element_located(locator))
    element.clear()
    element.send_keys(value)
    return element

def scroll_page(amount=500):
    driver.execute_script("window.scrollBy(0, arguments[0]);",amount)

def verify_html_validation(element, expected_valid):
    validity = element.get_property("validity")
    assert validity["valid"] == expected_valid, (
        f"Validation failed for {element.get_attribute('name')}. "
        f"Expected valid={expected_valid}"
    )

def verify_next_step(locator):
    return wait.until(EC.visibility_of_element_located(locator))

def upload_file(file_number, file_path):
    assert file_path.is_file(), (f"File does not exist: {file_path}"
                                 )
    file_inputs = driver.find_elements(By.CSS_SELECTOR,"input[type='file']")
    assert len(file_inputs) > file_number, (f"File input {file_number + 1} was not found."
                                            )

    file_input = file_inputs[file_number]
    file_input.send_keys(str(file_path.resolve()))
    print(f"File uploaded: {file_path.name}")

# MAIN REGISTRATION WORKFLOW

try:
    assert PASSWORD, (
        "Set the PARTNER_PASSWORD environment variable first."
    )

    # STEP 1: OPEN WEBSITE
    driver.get(BASE_URL)
    print("PASS: Website opened.")

    # STEP 2: LOGIN PAGE
    click_element((By.XPATH, "//p[normalize-space()='Login']"))
    click_element((By.XPATH, "//a[normalize-space()='Sign Up']"))
    print("PASS: Signup page opened.")

    # STEP 3: ACCEPT REMEMBER / TERMS OPTION
    remember = click_element((By.XPATH, "//button[@id='remember']"))
    # Verify the checkbox state if the button exposes it.
    checked = remember.get_attribute("aria-checked")

    if checked is not None:
        assert checked == "true", (
            "Remember checkbox was not selected."
        )

    click_element(
        (By.XPATH, "//button[normalize-space()='Continue']")
    )

    # STEP 4: PERSONAL DETAILS

    first_name = fill_field(
        (By.NAME, "firstName"),
        "Abinash"
    )

    last_name = fill_field(
        (By.NAME, "lastName"),
        "Malla"
    )

    email = fill_field(
        (By.NAME, "email"),
        EMAIL
    )

    # Validate email format before continuing.
    verify_html_validation(email, True)

    scroll_page(500)

    phone = fill_field(
        (By.XPATH,"//*[normalize-space()='Phone Number']/following::input[1]"),
        "9849658392"
    )

    password = fill_field(
        (By.NAME, "password"),
        PASSWORD
    )

    confirm_password = fill_field(
        (By.NAME, "confirmPassword"),
        PASSWORD
    )

    assert password.get_attribute("value") == (
        confirm_password.get_attribute("value")
    ), "Password and Confirm Password do not match."

    print("PASS: Personal details filled and verified.")

    click_element(
        (By.XPATH, "//button[@type='submit']")
    )

    # STEP 5: AGENCY DETAILS

    agency_name = fill_field(
        (By.ID, "_r_7u_-form-item"),
        "Abinash Malla"
    )

    role = fill_field(
        (By.NAME, "role_in_agency"),
        "Tester"
    )

    agency_email = fill_field(
        (By.NAME, "agency_email"),
        "support@theauthorizedpartner.com"
    )

    verify_html_validation(agency_email, True)

    scroll_page(500)

    website = fill_field(
        (By.NAME, "agency_website"),
        "https://authorized-partner.vercel.app"
    )

    address = fill_field(
        (By.NAME, "agency_address"),
        "Kathmandu"
    )

    region = click_element(
        (
            By.XPATH,
            "//span[@class='font-satoshi-regular text-translucent']"
        )
    )

    click_element(
        (By.XPATH, "//span[normalize-space()='Nepal']")
    )

    print("PASS: Agency details completed.")

    # STEP 6: PROFESSIONAL EXPERIENCE

    scroll_page(500)

    experience_dropdown = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//select")
        )
    )

    select = Select(experience_dropdown)

    select.select_by_visible_text("1 year")

    students = fill_field(
        (By.NAME, "number_of_students_recruited_annually"),
        "100"
    )

    focus_area = fill_field(
        (By.NAME, "focus_area"),
        "Undergraduate students to Nepal"
    )

    metrics = fill_field(
        (By.NAME, "success_metrics"),
        "80"
    )

    click_element(
        (By.XPATH, "//label[normalize-space()='Test Prepration']")
    )

    print("PASS: Professional experience completed.")

    click_element(
        (By.XPATH, "//button[normalize-space()='Next']")
    )

    # STEP 7: VERIFICATION AND PREFERENCES

    scroll_page(500)

    registration_number = fill_field(
        (By.NAME, "business_registration_number"),
        "11"
    )

    country_dropdown = click_element(
        (
            By.XPATH,
            "//*[contains(text(), 'Select Your Preferred Countries')]"
        )
    )

    click_element(
        (By.XPATH, "//span[normalize-space()='Nepal']")
    )

    institution_type = click_element(
        (By.XPATH, "//button[@id='_r_9e_-form-item']")
    )

    print(
        "PASS: Verification and preference fields completed."
    )


    # STEP 8: DOCUMENT UPLOAD

    # If the file input elements are created only
    # after clicking their respective upload areas,
    # click the upload area before locating the inputs.

    upload_file(0, FILE_1)

    upload_file(1, FILE_2)

    print("PASS: Document upload completed.")


    # STEP 9: FINAL SUBMISSION

    submit_button = click_element(
        (By.XPATH, "//button[@type='submit']")
    )

    assert submit_button.is_enabled()

    previous_url = driver.current_url

    submit_button.click()

    # Wait for a success message or page transition.
    def submission_completed(d):
        current_url = d.current_url
        body_text = d.find_element(By.TAG_NAME, "body").text.lower()
        return (
            current_url != previous_url
            or "success" in body_text
            or "submitted" in body_text
        )
    wait.until(submission_completed)
    print("PASS: Registration submission response detected.")
    print("Final URL:", driver.current_url)

except Exception as error:

    print("FAIL: Registration automation failed.")
    print("Error:", str(error))

    driver.save_screenshot(
        "registration_failure.png"
    )

    raise

finally:

    driver.quit()

    print("Browser closed.")

