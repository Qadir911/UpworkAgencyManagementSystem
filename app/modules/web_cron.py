import undetected_chromedriver as uc

from selenium.webdriver.support.ui import webDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

from dotenv import load_dotenv
import os

load_dotenv()

options = uc.ChromeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--start-maximized")

email = os.environ.get('UPWORK_EMAIL')
password = os.environ.get('UPWORK.PASSWORD')

driver = uc.Chrome(options=options,version_main=138)
wait = WebDriverWait(driver,20)
'''
driver.get("https://www.upwork.com/ab/account-security/login")

email_path  = "//input[@id='login_username']"
continue_button_path = "//button[@id='login_password_continue']"
password_path  = "//input[@id='login_password']"
login_button_path = "//button[@id='login_control_continue']"

email_element = EC.visibility_of_element_located((By.XPATH,email_path))
email_input =wait.until(email_element)
email_input.send_keys("maham99.pk@gmail.com")

continue_button_element = EC.visibility_of_element_located((By.XPATH,continue_button_path))
continue_button = wait.until(continue_button_element)
continue_button.click()

password_element = EC.visibility_of_all_elements_located((By.XPATH,password_path))
password_input = wait.until(password_element)
password_input.set_keys('')

login_button_element = EC.visibility_of_element_located((By.XPATH,login_button_path))
login_button = wait.until(continue_button_element)
login_button.click()

'''

#DIV[@class='someclass']/div[@class='someclass'] -- direct child
#DIV[@class='someclass']//div[@class='someclass'] -- child nested inside




