from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.models.db import get_db_connection
from app.services.taskServices import create_task,get_tasks,edit_task,get_task
from app.services.jobServices import get_job_by_id
from app.services.userServices import get_user_by_role
from app.services.projectServices import get_project_by_job_id
from app.services.projectServices import get_projects
from datetime import datetime

@app.route('/tasks',methods=["GET"])
@login_required
@role_required('Admin','Project Managers','Team Members')
def tasks():
    try:
        tasks = get_tasks()
        print(tasks)
        return render_template("tasks/tasks.html",tasks = tasks)
    except Exception as e:
        print("Error: ", e)


@app.route('/task-form/<action>',methods=["GET"])
@login_required
@role_required('Admin','Project Managers','Team Members')
def task_form(action):

    projects = get_projects()
    print(projects)
    
    jobs = []
    for project in projects:
        job = get_job_by_id(project["job_id"])
        if job:
            jobs.append(job)
    print(jobs)      
    team = get_user_by_role()
    
    print(team)
    
    if action == 'add':
        return render_template("tasks/taskForm.html",action=action,jobs=jobs,all_users = team)
    elif action == 'edit':

        email = request.args.get('email')
        if not email:
            return render_template('404.html')
        
        job_id = request.args.get('job_id')
        if not job_id:
            return render_template('404.html')
        
        created_datetime = request.args.get('created_datetime')
        if not created_datetime:
            return render_template('404.html')
        
        task = get_task(email,job_id,created_datetime)
        print(task)

        if not task:
            return render_template('404.html')
        
        return render_template("tasks/taskForm.html",action=action,task = task,jobs=jobs,all_users = team)
    

@app.route('/submit-task/<action>',methods=["POST"])
@login_required
@role_required('Admin','Project Managers','Team Members')
def submit_task(action):
    try:
        
        data={
        'assigned_to_email': request.form.get('assigned_to_email'),
        'job_id' : request.form.get('job_id'),
        'deadline_datetime': request.form.get('deadline_datetime'),
        'completed_datetime': request.form.get('completed_datetime'),
        'priority': request.form.get('priority'),
        'description': request.form.get('description'),
        'status': request.form.get('status'),
        'created_datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        }

        print(data,"data posted")

        ##project = get_project_by_job_id(data['job_id'])
        ##if project is None:
            ##return render_template("404.html")
        ##data['owner_email'] = project['owner_email']

        if action=='add':
            create_task(data)
        elif action=='edit':
            edit_task(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('tasks')
        return response
    except Exception as e:
        return str(e),500

    

    
    

