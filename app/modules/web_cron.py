import undetected_chromedriver as uc

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

from dotenv import load_dotenv
import os
import random
import time

load_dotenv()

options = uc.ChromeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--start-maximized")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36")

''''

email = os.environ.get('UPWORK_EMAIL')
password = os.environ.get('UPWORK_PASSWORD')

driver = uc.Chrome(options=options,version_main=138)
wait = WebDriverWait(driver,20)

def enter_keys_with_random_delays(element,text):
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(0.05, 0.2))

def hover_and_click(driver,element):
    actions = ActionChains(driver)
    actions.move_to_element(element).pause(random.uniform(0.1,0.9)).click().perform()


driver.get("https://www.upwork.com/ab/account-security/login")

email_path  = "//input[@id='login_username']"
continue_button_path = "//button[@id='login_password_continue']"
password_path  = "//input[@id='login_password']"
login_button_path = "//button[@id='login_control_continue']"

try:
    email_element = EC.visibility_of_element_located((By.XPATH,email_path))
    email_input =wait.until(email_element)
    hover_and_click(driver,email_input)
    enter_keys_with_random_delays(email_input,email)
except Exception as e:
    print("Error in entering the email",e)

try:
    continue_button_element = EC.visibility_of_element_located((By.XPATH,continue_button_path))
    continue_button = wait.until(continue_button_element)
    hover_and_click(driver,continue_button)
except Exception as e:
    print("Error in clicking the continue button",e)

try:     
    password_element = EC.visibility_of_element_located((By.XPATH,password_path))
    password_input = wait.until(password_element)
    hover_and_click(driver,password_input)
    enter_keys_with_random_delays(password_input,password)
except Exception as e:
    print("Error in entering the password",e)

try:
    login_button_element = EC.visibility_of_element_located((By.XPATH,login_button_path))
    login_button = wait.until(login_button_element)
    hover_and_click(driver,login_button)
except Exception as e:
    print("Error in clicking the login button",e)

time.sleep(10)
current_url = driver.current_url

if current_url:
    print('Login Successful')
else:
    print('Login Failed')
    driver.quit()
    exit()

time.sleep(10)

#DIV[@class='someclass']/div[@class='someclass'] -- direct child
#DIV[@class='someclass']//div[@class='someclass'] -- child nested inside

job_feed_path = "//div[@data-test='job-tile-list']"
job_feed = EC.visibility_of_element_located((By.XPATH,job_feed_path))
job_feed_elements = wait.until(job_feed)

visible_job = "//section[@data-ev-sublocation='job_feed_tile']"
job_tiles = EC.visibility_of_all_elements_located((By.XPATH,visible_job))
job_tiles_elements = wait.until(job_tiles)

job_details=[]

for job in job_tiles_elements:
    job_dict={}

    job_details_content_page = "//div[@class='job-details-content']"

    title_element = job.find_element(By.XPATH, ".//h3[contains(@class, 'job-tile-title')]")
    job_dict['title'] = title_element.text.strip()

    skills=[]
    skills_elements = job.find_elements(By.XPATH, ".//a[contains(@class, 'air3-token') and @data-test='attr-item']")
    for skill in skills_elements:
        skills.append(skill.text.strip())
    job_dict['skills'] = skills

    
    job_details.append(job_dict)


print(job_details)




sidebar_card = "//div[@data-v-6dae415b='' and class='sidebar air3-card-sections']"
client_payment_verification="//div[@data-v-666a16d8='']"
link = "//input[@aria-label='Job link']"

connects = "//div[@data-v-4c041df8='']"
description = "//p[@data-v-f3c6042e='']"

'''
