from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.jobServices import create_job, edit_job, get_jobs, get_job_by_id,delete_job
from datetime import date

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
    
    if action == 'add':
        return render_template("jobs/jobForm.html",action=action,current_date = date.today())
    
    elif action == 'edit':

        job_id = request.args.get('job_id')
        if not job_id:
            print('Job Id not found')
        
        job = get_job_by_id(job_id)
        if not job:
            print('Job not found')
        
        return render_template("jobs/jobForm.html",action=action,job = job)
    
@app.route('/submit-job/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_job(action):
    try:
        job_data={

        'title' : request.form.get('title'),
        'description' : request.form.get('description'),
        'date_posted' : None if request.form.get('date_posted') == '' else request.form.get('date_posted'),
        'skills_requested' : request.form.get('skills_requested'),
        'expected_cost' : request.form.get('expected_cost'),
        'expected_earning' : request.form.get('expected_earning'),
        'client_rating' : request.form.get('client_rating'),
        'feasibility_score' : request.form.get('feasibility_score'),
        'link': request.form.get('link'),
        'status': request.form.get('status'),
        'acceptance_status' : request.form.get('acceptance_status'),
        }

        job_data['expected_cost'] = float(job_data['expected_cost']) if job_data['expected_cost'] else None
        job_data['expected_earning'] = float(job_data['expected_earning']) if job_data['expected_earning'] else None
        job_data['client_rating'] = float(job_data['client_rating']) if job_data['client_rating'] else None
        job_data['feasibility_score'] = float(job_data['feasibility_score']) if job_data['feasibility_score'] else None
        
        print(job_data,"job data for add/edit")

        if action=='add':
            job_data['proposal_generated'] = 'No'
            job_data['deleted'] = 'No'
            job_data['created_at'] = date.today()

            create_job(job_data)

        elif action=='edit':
            job_id = request.args.get('job_id')
            
            if not job_id:
                print('job id not found')

            job_data['job_id'] = job_id
            
            edit_job(job_data)

        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('jobs')
        return response
    except Exception as e:
        return str(e),500


@app.route('/delete-job',methods=["POST"])
@login_required
@role_required('Admin')
def delete_job_route():
    try:
        data={
        'job_id' : request.form.get('job_id')
        }

        print(data,"data posted in delete form")

        #add validation
        delete_job(data['job_id'])

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('jobs')
        return response
    except Exception as e:
        return str(e),500