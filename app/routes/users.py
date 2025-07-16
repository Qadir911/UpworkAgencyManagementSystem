from flask import Flask, redirect, render_template, request,make_response, session,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.models.db import get_db_connection
from app.services.userServices import create_user,get_users,get_user_by_email,edit_user
from app.services.relationshipServices import create_relationship, edit_relationship, get_user_relationship

@app.route('/users',methods=["GET"])
@login_required
@role_required('Admin')
def users():
    try:
        users = get_users()
        return render_template("users/users.html",users = users)
    except Exception as e:
        print("Error: ", e)


@app.route('/user-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def user_form(action):
    users = get_users()
    
    if action == 'add':
        return render_template("users/userForm.html",action=action,all_users=users)
    elif action == 'edit':

        email = request.args.get('email')
        if not email:
            return render_template('404.html')
        
        user = get_user_by_email(email)

        relationship = get_user_relationship(email)
        print(relationship,"rel")

        if(relationship):
            user['manager_email'] = relationship['manager_email']
            user['role'] = relationship['role']
            user['status'] = relationship['status']

        if not user:
            return render_template('404.html')
        
        return render_template("users/userForm.html",action=action,user = user,all_users=users)
    
@app.route('/submit-user/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_user(action):
    try:
        hourly_rate = request.form.get('hourly_rate')
        milestone_rate = request.form.get('milestone_rate')
        connects_balance = request.form.get('connects_balance')
    
        user_data={
        'first_name' : request.form.get('first_name'),
        'last_name' : request.form.get('last_name'),
        'contact': request.form.get('contact'),
        'email' : request.form.get('email'),
        'upwork_profile' : request.form.get('upwork_profile'),
        'title' : request.form.get('title'),
        'hourly_rate': float(hourly_rate) if hourly_rate else None,
        'milestone_rate': float(milestone_rate) if milestone_rate else None,
        'connects_balance': int(connects_balance) if connects_balance else None,
        'password': request.form.get('password'),
        
        }

        if request.form.get('manager_email') == '':
            manager = request.form.get('email')
        else:
            manager = request.form.get('manager_email') 

        relationship_data = {
            'user_email' : request.form.get('email'),
            'status': request.form.get('status'),
            'manager_email':manager ,
            'role': request.form.get('role')
        }

        print(relationship_data,"rel")

        if action=='add':
            create_user(user_data)
            create_relationship(relationship_data)

        elif action=='edit':
            edit_user(user_data)
            edit_relationship(relationship_data)

        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('users')
        return response
    except Exception as e:
        return str(e),500

    

