from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.projectServices import get_projects_by_email

@app.route('/user-projects',methods=["GET"])
@login_required
@role_required('Admin')
def user_projects():
    try:
        email = request.args.get('email')

        if not email:
            print('email not found')
        
        projects = get_projects_by_email(email)
        print(projects)

        return render_template("projectHistory/projectHistory.html",projects=projects,email = email)
    except Exception as e:
        print("Error: ", e)
    
