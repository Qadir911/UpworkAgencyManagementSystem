from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.services.jobServices import get_jobs

@app.route('/viewActiveJobs',methods=["GET"])

def active_jobs():
    try:
        jobs = get_jobs()
        filtered_jobs = []
        if jobs:
 
            

            total_jobs = len(jobs)

            for job in jobs:
                if job['status'] == 'Active':
                    filtered_jobs.append(job)
            
            total_active_jobs = len(filtered_jobs)
            percent = (total_active_jobs/total_jobs) * 100
            print(percent)

        return render_template("dashboard/viewActiveJobs.html",jobs = filtered_jobs)
    except Exception as e:
        print("Error: ", e)