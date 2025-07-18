from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.models.db import get_db_connection
from app.services.projectServices import create_project,get_projects,edit_project,get_project_by_email_and_job_id,delete_project
from app.services.proposalServices import get_proposals,get_accepted_proposals
from app.services.jobServices import get_jobs,get_job_by_id
from app.services.taskServices import get_tasks_per_project
from datetime import datetime

@app.route('/projects',methods=["GET"])
@login_required
@role_required('Admin','Manager')
def projects():
    try:
        projects = get_projects()

        return render_template("projects/projects.html",projects = projects)
    except Exception as e:
        print("Error: ", e)


@app.route('/project-form/<action>',methods=["GET"])
@login_required
@role_required('Admin','Manager')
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
    # filtered_proposals = []
    # for proposal in proposals:
    #     exists = False
    #     for project in projects: 
    #         if proposal['job_id'] == project['job_id'] and proposal['owner_email'] == project['owner_email']:
    #             exists = True
    #             break
    #     if not exists:
    #         filtered_proposals.append(proposal)

    print(proposals)
    #print(filtered_proposals)
    

   

    

    if action == 'add':
        jobs_dict = {}
        #for proposal in filtered_proposals:
        for proposal in proposals:
            job  = get_job_by_id(proposal['job_id'])
            if job!=None:
                jobs_dict[job['job_id']] = job['title']


        print(jobs_dict, "job dictionary")


        return render_template("projects/projectForm.html",action=action,proposals=proposals,jobs=jobs_dict)
    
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
@role_required('Admin','Manager')
def submit_project(action):
    try:
        data={
        'title': request.form.get('title'),
        'description': request.form.get('description'),
        'created_at': datetime.now(),
        }

        proposal_info = request.form.get('proposal_info')
        if proposal_info:
            data['job_id'], data['owner_email'] = proposal_info.split('|')

        print(data,"formdata")

        
        if action=='add':
            find_project = get_project_by_email_and_job_id(data['owner_email'],data['job_id'])
            print(find_project)
            if not find_project:
                create_project(data)
            elif find_project['deleted'] == 'Yes':
                edit_project(data)
                delete_project(data['owner_email'],data['job_id'],"No")
        elif action=='edit':
            
            data['owner_email'] = request.form.get('owner_email')
            data['job_id'] = request.form.get('job_id')
            print(data,"formdataedit")
            edit_project(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('projects')
        return response
    except Exception as e:
        print(e,"error")
        return str(e),500

    

@app.route('/delete-project',methods=["POST"])
@login_required
@role_required('Admin','Manager')
def delete_project_route():
    try:
        data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : request.form.get('job_id'),
        }

        print(data,"data posted in delete form")

        #add validation
        delete_project(data['owner_email'],data['job_id'],"Yes")

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('projects')
        return response
    except Exception as e:
        return str(e),500

    

@app.route('/project-tasks',methods=["GET"])
@login_required
@role_required('Admin','Manager')
def project_tasks():
    try:
        owner_email = request.args.get('owner_email')
        if not owner_email:
            print('Email not found')

        job_id = request.args.get('job_id')
        if not job_id:
            print('Job not found')
        
        tasks = get_tasks_per_project(owner_email,job_id)

        return render_template("projects/viewTasks.html",tasks = tasks)
    except Exception as e:
        print("Error: ", e)
