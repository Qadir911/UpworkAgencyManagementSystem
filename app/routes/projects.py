from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.models.db import get_db_connection
from app.services.projectServices import create_project,get_projects,edit_project

@app.route('/projects',methods=["GET"])
def projects():
    try:
        projects = get_projects()
        print(projects)
        return render_template("projects/projects.html",projects = projects)
    except Exception as e:
        print("Error: ", e)


@app.route('/project-form/<action>',methods=["GET"])
def project_form(action):
    if action == 'add':
        return render_template("projects/projectForm.html",action=action)
    elif action == 'edit':

        owner_email = request.args.get('owner_email')
        if not owner_email:
            return render_template('404.html')
        
        project = get_project_by_email(owner_email)

        if not project:
            return render_template('404.html')
        
        return render_template("projects/projectForm.html",action=action,project = project)
    
@app.route('/submit-project/<action>',methods=["POST"])
def submit_project(action):
    try:
        user_data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : request.form.get('job_id'),
        'title': request.form.get('title'),
        'description': request.form.get('description'),
        'created_at': request.form.get('created_at'),
        }

        print(user_data)

        if action=='add':
            create_project(user_data)
        elif action=='edit':
            edit_project(user_data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('projects')
        return response
    except Exception as e:
        return str(e),500

    

