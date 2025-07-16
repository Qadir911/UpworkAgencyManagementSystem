from flask import make_response, request, session
from google import genai
from dotenv import load_dotenv
import os
from app.services.jobServices import get_jobs
from app.services.proposalServices import create_proposal
from datetime import datetime
from app import app
# The client gets the API key from the environment variable `GEMINI_API_KEY`.

load_dotenv()

api_key = os.environ.get('GEMINI_KEY')

@app.route('/generate-proposals', methods=['POST'])
def generate_proposals():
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

        Create a professional proposal that would be worthy of using for bidding on this job and that I can send
        directly to the client without making any sort of modifications. Send it on behalf of the name
        Agency 101

        """


        response = client.models.generate_content(
            model="gemini-2.5-flash", contents=prompt
        )
        print(response.text)
        data={
            'owner_email' : session.get('email'),
            'job_id' : job['job_id'],
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'content':response.text,
            'acceptance_status':'Pending',
            'deleted' : 'No'
            }
        try:
            create_proposal(data)
        except Exception as e:
            print(e)


