from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.jobServices import create_job, edit_job, get_jobs, get_job_by_id

@app.route('/jobs',methods=["GET"])
@login_required
@role_required('Admin')
def jobs():
    try:
        jobs = get_jobs()
        return render_template("jobs/jobs.html",jobs = jobs)
    except Exception as e:
        print("Error: ", e)


@app.route('/job-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def job_form(action):
    users = get_jobs()
    
    if action == 'add':
        return render_template("jobs/jobForm.html",action=action)
    
    elif action == 'edit':

        job_id = request.args.get('job_id')
        if not job_id:
            return render_template('404.html')
        
        job = get_job_by_id(job_id)
        if not job:
            return render_template('404.html')
        
        return render_template("jobs/jobForm.html",action=action,job = job)
    
@app.route('/submit-job/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_job(action):
    try:
        job_data={

        'title' : request.form.get('title'),
        'description' : request.form.get('description'),
        'deadline' : None if request.form.get('deadline') == '' else request.form.get('deadline') ,
        'date_posted' : None if request.form.get('date_posted') == '' else request.form.get('date_posted'),
        'connects_required' : request.form.get('connects_required'),
        'category' : request.form.get('category'),
        'skills_requested' : request.form.get('skills_requested'),
        'stage' : request.form.get('stage'),
        'expected_cost' : request.form.get('expected_cost'),
        'expected_earning' : request.form.get('expected_earning'),
        'client_rating' : request.form.get('client_rating'),
        'feasibility_score' : request.form.get('feasibility_score'),
        'link': request.form.get('link'),
        'status': request.form.get('status'),
        'acceptance_status' : request.form.get('acceptance_status'),
        
        }

        print(job_data)

        if action=='add':
            create_job(job_data)

        elif action=='edit':
            job_id = request.args.get('job_id')
            print(job_id,"here")
            if not job_id:
                return render_template('404.html')
            job_data['job_id'] = job_id
            
            edit_job(job_data)

        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('jobs')
        return response
    except Exception as e:
        return str(e),500

    

