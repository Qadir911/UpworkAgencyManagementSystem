from flask import make_response, url_for
from app import app
import undetected_chromedriver as uc

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException

from dotenv import load_dotenv
import os
import random
import time

from app.services.budgetRulesServices import get_rule_by_status
from app.services.jobServices import save_filtered_jobs_to_db

load_dotenv()

def scraper():
    options = uc.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--incognito")
    options.add_argument("--start-maximized")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36")

    email = os.environ.get('UPWORK_EMAIL')
    password = os.environ.get('UPWORK_PASSWORD')




    driver = uc.Chrome(options=options,version_main=138)
    wait = WebDriverWait(driver, 60) 

    def enter_keys_with_random_delays(element,text):
        for char in text:
            element.send_keys(char)
            time.sleep(random.uniform(0.05, 0.2))

    def hover_and_click(driver,element):
        actions = ActionChains(driver)
        actions.move_to_element(element).pause(random.uniform(0.1,0.9)).click().perform()

    def human_like_scroll(driver, total_scrolls=10, scroll_pause=0.3, scroll_step=300):
        for _ in range(total_scrolls):
            #scroll the page vertically by a small step
            driver.execute_script(f"window.scrollBy(0, {scroll_step});")
            time.sleep(scroll_pause + random.uniform(0.1, 0.4)) 


    driver.get("https://www.upwork.com/ab/account-security/login")

    #driver.get("https://www.upwork.com/nx/jobs/search/")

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


    feed = EC.visibility_of_element_located((By.XPATH,"//div[@class='air3-card-sections feeds-card px-md-0 py-md-0 px-4x pt-5x pb-7x my-5']"))
    job_feed = wait.until(feed)

    def close_popup_if_present():
        try:
            close_button_popup = driver.find_element(By.XPATH,"//button[normalize-space(text())='Close']")
            close_button_popup.click()
            print("Popup with 'Close' button dismissed.")
            time.sleep(1)

        except NoSuchElementException:
            print("No popup with 'Close' button found.")
            pass


    close_popup_if_present()

    best_match = EC.visibility_of_element_located((By.XPATH,"//div[@data-test='feed-best-match']"))
    job_feed_best_match = wait.until(best_match)

    print("Job tiles found!")
    print("job_feed_best_macth")

    def scroll_until_no_new_job(driver,step=300,scroll_pause=0.3,max_idle_checks=5):
        last_height = 0
        idle_checks = 0
        while True:
            current_webpage_height = driver.execute_script("return document.body.scrollHeight")
            vertical_height_covered = 0

            while vertical_height_covered < current_webpage_height:

                driver.execute_script(f"window.scrollBy(0,{step})")
                time.sleep(scroll_pause + random.uniform(0.1, 0.4)) 
                vertical_height_covered += step

            time.sleep(2 + random.uniform(0.5, 1.5))

            new_height = driver.execute_script("return document.body.scrollHeight")
            
            if new_height == last_height:
                idle_checks += 1
                if idle_checks >= max_idle_checks:
                    print("No new content detected after several checks — reached the bottom.")
                    break
            else:
                last_height = new_height
                idle_checks = 0

            tiles = driver.find_elements(By.XPATH, '//section[@data-ev-sublocation="job_feed_tile"]')
            current_job_count = len(tiles)

            print(current_job_count)



    scroll_until_no_new_job(driver)
    #scroll_until_no_new_jobs(driver)

    tiles = driver.find_elements(By.XPATH, "//section[@data-ev-sublocation='job_feed_tile']")
    current_count = len(tiles)
    print(f"Jobs loaded: {current_count}")


    tiles = EC.visibility_of_all_elements_located((By.XPATH,"//section[@data-ev-sublocation='job_feed_tile']"))
    tiles_elements = wait.until(tiles)

    jobs_extracted = []

    job_title_path = "//h3[@class='my-0 p-sm-right job-tile-title h5']"
    for job in tiles_elements:
        job_extracted = {}
        try:
            title = job.find_element(By.XPATH,".//h3[contains(@class, 'job-tile-title')]/a")
            job_extracted["title"] = title.text.strip()
            job_extracted["link"] = title.get_attribute('href')

            """driver.get(job_extracted["link"])
            time.sleep(random.uniform(3, 6))
            sidebar_path = "//div[@class='sidebar air3-card-sections']"
            sidebar_element = EC.visibility_of_element_located((By.XPATH,sidebar_path))
            sidebar = wait.until(sidebar_element)

            connects = sidebar.find_element(By.XPATH,".//span[contains(text(), 'Required Connects to submit a proposal:')]/following-sibling::span[1]")
            job_extracted["connects_required"] = connects.text.strip()"""

        except Exception as e:
            print(e)
            job_extracted["title"] = ''
            job_extracted["link"] = ''
            #job_extracted["connects_required"] = 0

        try:
            billing_type = job.find_element(By.XPATH,".//strong[contains(@data-test='job-type')]")#fixed/hourly
            job_extracted["billing_type"] = billing_type.text.strip()
        except Exception as e:
            print(e)
            job_extracted["billing_type"] = ''

        try:
            max_budget = job.find_element(By.XPATH,".//span[contains(@data-test,\"budget\")]")
            job_extracted["max_budget"] = max_budget.text.strip()
        except Exception as e:
            print(e)
            job_extracted["max_budget"] = ''

        try:
            expertise_level = job.find_element(By.XPATH,'.//span[contains(@data-test,"contractor-tier")]')
            job_extracted["expertise_level"] = expertise_level.text.strip()
        except Exception as e:
            print(e)
            job_extracted["expertise_level"] = ''

        try:
            job_description = job.find_element(By.XPATH,'.//span[contains(@data-test,"job-description-text")]')
            job_extracted["job_description"] = job_description.text.strip()
        except Exception as e:
            print(e)
            job_extracted["job_description"] = ''
        
        try:
            posted_on_element = job.find_element(By.XPATH,'//span[contains(@data-test,"posted_on")]')
            job_extracted["date_posted"] = posted_on_element.text.strip()
        except Exception as e:
            print(e)
            job_extracted["date_posted"] = ''
        
        try:
            skills_elements = job.find_elements(By.XPATH, ".//a[@data-test='attr-item']")
            skills = []
            for skill in skills_elements:
                skills.append(skill.text.strip())
            job_extracted["skills_required"] = skills
        except Exception as e:
            print(e)
            job_extracted["skills_required"] = ''
        
        try:
            payment_status_element = job.find_element(By.XPATH, ".//small[@data-test='payment-verification-status']")
            job_extracted["payment_verification_status"] = payment_status_element.text.strip()
        except Exception as e:
            print(e)
            job_extracted["payment_verification_status"] = ''

        try:
            rating_element = job.find_element(By.CLASS_NAME, "air3-rating-foreground")
            style = rating_element.get_attribute("style")
            width = float(style.replace("width:", "").replace("px;", "").strip())
            rating = round(width / 15.2, 1) 
            job_extracted["client_rating_threshold"] = rating
        except Exception as e:
            print(e)
            job_extracted["client_rating_threshold"] = 0

        jobs_extracted.append(job_extracted)

    print(jobs_extracted)
    return jobs_extracted



def filter_acc_to_rules(jobs):
    rules = get_rule_by_status('Active')
    filtered_jobs = []
    if rules:
        for jobs_extracted in jobs:
            max_budget_approved = False
            client_rating_threshold_approved = False
            billing_type_approved= False
            client_payment_verification_approved = False
            expertise_level_rule_approved = False

            for rule in rules:
                score = 0
                max_budget_str = jobs_extracted.get("max_budget", "").replace("$", "").replace(",", "").strip()
                max_budget = float(max_budget_str) if max_budget_str else 0.0
                if rule['max_budget'] != None:
                    if rule['max_budget'] <= max_budget:
                        score+=1
                        max_budget_approved = True
                else:
                    max_budget_approved = True
                    score+=1

                if rule['client_rating_threshold'] != None:
                    extracted_rating = float(jobs_extracted.get("client_rating_threshold", 0))
                    if rule['client_rating_threshold' ]<= extracted_rating:
                        client_rating_threshold_approved = True
                        score+=1
                else:
                    client_rating_threshold_approved = True
                    score+=1


                if rule['client_payment_verification'] != None:
                    if rule['client_payment_verification'] == 'Yes' and jobs_extracted["payment_verification_status"] == 'Payment verified':
                        client_payment_verification_approved = True
                        score+=1
                    if rule['client_payment_verification']== 'No' and jobs_extracted["payment_verification_status"] == 'Payment unverified':
                        client_payment_verification_approved = True
                        score+=1
                else:
                    client_payment_verification_approved = True
                    score+=1

                if rule["billing_type"] != None:
                    if  jobs_extracted["billing_type"].lower() in rule['billing_type'].lower():
                        billing_type_approved = True
                        score+=1
                else:
                    billing_type_approved = True
                    score+=1

                
                if rule['expertise_level'] != None:
                    if  jobs_extracted["expertise_level"].lower() in rule['expertise_level'].lower():
                        expertise_level_rule_approved = True
                        score+=1
                else:
                    expertise_level_rule_approved = True
                    score+=1

                # if rule['skills_required']:
                #     for skill in jobs_extracted["skills_required"]:
                #         if skill.lower() in rule['skills_required'].lower():
                #             skills_required_approved = True
                #             break
                # else:
                #     skills_required_approved = True
                jobs_extracted['feasibility Score'] = score
                if score>2:
                    filtered_jobs.append(jobs_extracted)
                    break

    else:
        filtered_jobs = jobs
    print(filtered_jobs)
    return filtered_jobs

@app.route('/scrpae',methods = ['POST'])
def scrape():
    jobs = scraper()
    print(jobs)

    filtered_jobs = filter_acc_to_rules(jobs)


    try:
        save_filtered_jobs_to_db(filtered_jobs)

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('jobs')
        return response
    except Exception as e:
        print(e)
