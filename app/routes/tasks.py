from flask import Flask, render_template, request,make_response, session,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.models.db import get_db_connection
from app.services.taskServices import create_task,get_tasks,edit_task,get_task,get_tasks_by_email,edit_status,delete_task
from app.services.jobServices import get_job_by_id
from app.services.userServices import get_user_by_role
from app.services.projectServices import get_project_by_job_id
from app.services.projectServices import get_projects
from datetime import datetime

@app.route('/tasks',methods=["GET"])
@login_required
@role_required('Admin','Manager','Team Member')
def tasks():
    try:
        if session.get('role') == 'Admin' or session.get('role') == 'Project Managers':
            tasks = get_tasks()
            print(tasks)
            if not tasks:
                tasks = []
        else:
            email = session.get('email')
            if email != None:
                tasks = get_tasks_by_email(email)
            else:
                tasks = []
        return render_template("tasks/tasks.html",tasks = tasks)
    except Exception as e:
        print("Error: ", e)


@app.route('/task-form/<action>',methods=["GET"])
@login_required
@role_required('Admin','Manager','Team Member')
def task_form(action):

    projects = get_projects()
    if not projects:
        print('projects not found')

    print(projects)

    team = get_user_by_role()
    if not team:
        print('teams not found')
    print(team)
    
    if action == 'add':
        return render_template("tasks/taskForm.html",action=action,projects=projects,all_users = team)
    elif action == 'edit':

        email = request.args.get('email')
        if not email:
            print('email not found')
        
        job_id = request.args.get('job_id')
        if not job_id:
            print('job id not found')
        
        created_datetime = request.args.get('created_datetime')
        if not created_datetime:
            print('created_datetime not found')
        
        task = get_task(email,job_id,created_datetime)
        print(task,"task found")

        if not task:
            print('task not found')
        
        return render_template("tasks/taskForm.html",action=action,task = task,projects = projects,all_users = team)
    

@app.route('/submit-task/<action>',methods=["POST"])
@login_required
@role_required('Admin','Manager','Team Member')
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

        if data['completed_datetime'] =='':
            data['completed_datetime'] = None

        proposal_info = request.form.get('proposal_info') 
        if proposal_info:
            data['job_id'], data['owner_email'] = proposal_info.split('|')

        print(data,"formdata")

        if action=='add':
            create_task(data)
        elif action=='edit':
            data['created_datetime'] = request.form.get('created_datetime')
            data['owner_email'] = request.form.get('owner_email')
            data['job_id'] = request.form.get('job_id')
            role = session.get('role')
            if role == 'Admin' or role=='Manager':
                edit_task(data)
            else:
                edit_status(data)
        else:
            return render_template('404.html')

        response = make_response('',201)
        response.headers['HX-Redirect'] = url_for('tasks')
        return response
    except Exception as e:
        return str(e),500


@app.route('/delete-task',methods=["POST"])
@login_required
@role_required('Admin')
def delete_task_route():
    try:
        data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : request.form.get('job_id'),
        'created_datetime' : request.form.get('created_datetime'),
        }

        print(data,"data posted in delete form")

        #add validation
        delete_task(data['owner_email'],data['job_id'],data['created_datetime'])

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('tasks')
        return response
    except Exception as e:
        return str(e),500

    

    

    
    

