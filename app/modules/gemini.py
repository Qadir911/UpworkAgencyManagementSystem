from flask import request
from google import genai
from dotenv import load_dotenv
import os
from app.services.jobServices import get_jobs
from app.services.proposalServices import create_proposal
import datetime

# The client gets the API key from the environment variable `GEMINI_API_KEY`.

load_dotenv()
api_key = os.environ.get('GEMINI_KEY')

client = genai.Client(api_key=api_key)
print(f"Current working directory: {os.getcwd()}")
try:
    with open('./app/modules/resume.txt') as f:
        profile = f.read()
except FileNotFoundError:
    print("Error: resume.txt file not found.")
    profile = ""

jobs = get_jobs()
for job in jobs:
    prompt = f"""
    I am an upwork freelancer. I have found a good opprotunity.
    My profile is given below: {profile}

    Here is the job that I am proposing for:
    title: {job['title']}
    job description: {job['description']}
    skills_required: {job['skills_requested']}

    Create a professional proposal that would be worthy of using for bidding on this job

    """


    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )
    print(response.text)
    """data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : job['job_id'],
        'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'content':response.text
        }
    try:
        create_proposal(data)
    except Exception as e:
        print(e)"""
