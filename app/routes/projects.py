from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.models.db import get_db_connection
from app.services.projectServices import create_project,get_projects,edit_project,get_project_by_email_and_job_id
from app.services.proposalServices import get_proposals,get_accepted_proposals
from app.services.jobServices import get_jobs,get_job_by_id
from datetime import datetime

@app.route('/projects',methods=["GET"])
@login_required
@role_required('Admin')
def projects():
    try:
        projects = get_projects()

        return render_template("projects/projects.html",projects = projects)
    except Exception as e:
        print("Error: ", e)


@app.route('/project-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def project_form(action):

    proposals = get_accepted_proposals('Accepted')
    if not proposals:
        print('not found')
        #add pop up instead of 404 - proposals not found
        #return render_template('404.html')

    projects = get_projects()
    if not projects:
        print('not found')
        #add pop up instead of 404 - proposals not found
        #return render_template('404.html')
    filtered_proposals = []
    for proposal in proposals:
        exists = False
        for project in projects: 
            if proposal['job_id'] == project['job_id'] and proposal['owner_email'] == project['owner_email']:
                exists = True
                break
        if not exists:
            filtered_proposals.append(proposal)

    print(proposals)
    print(filtered_proposals)
    

   

    

    if action == 'add':
        jobs_dict = {}
        for proposal in filtered_proposals: 
            job  = get_job_by_id(proposal['job_id'])
            if job!=None:
                jobs_dict[job['job_id']] = job['title']


        print(jobs_dict, "job dictionary")


        return render_template("projects/projectForm.html",action=action,proposals=filtered_proposals,jobs=jobs_dict)
    
    elif action == 'edit':
        jobs_dict = {}
        for proposal in proposals: 
            job  = get_job_by_id(proposal['job_id'])
            if job!=None:
                jobs_dict[job['job_id']] = job['title']


        print(jobs_dict, "job dictionary")
        owner_email = request.args.get('owner_email')
        if not owner_email:
            #add pop up instead of 404
            print('could not find the email')

        print(owner_email)

        job_id = request.args.get('job_id')
        if not job_id:
            #add pop up instead of 404
            print('could not find the job id')

        print(job_id)

        project = get_project_by_email_and_job_id(owner_email,job_id)
        if not project:
            #add pop up instead of 404
            print('couldnot find project')
        print(project,"project received")

        return render_template("projects/projectForm.html",action=action, project = project,proposals=proposals,jobs=jobs_dict)
    else:
        return render_template('404.html')    
    
@app.route('/submit-project/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_project(action):
    try:
        data={
        'job_id' : request.form.get('job_id'),
        'title': request.form.get('title'),
        'description': request.form.get('description'),
        'created_at': datetime.now(),
        }


        proposals = get_accepted_proposals('Accepted')
        if not proposals:
            print('not found')
            #add pop up instead of 404 - proposals not found
            #return render_template('404.html')

        print(proposals)

        for proposal in proposals:
            if proposal['job_id'] == data['job_id']:
                data['owner_email'] = proposal['owner_email']
        print(data,"formdata")

        if action=='add':
            create_project(data)
        elif action=='edit':
            edit_project(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('projects')
        return response
    except Exception as e:
        return str(e),500

    

