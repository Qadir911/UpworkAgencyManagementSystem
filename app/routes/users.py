from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.models.db import get_db_connection
from app.services.userServices import create_user,get_users,get_user_by_email,edit_user

@app.route('/users',methods=["GET"])
def users():
    try:
        users = get_users()
        print(users)
        return render_template("users/users.html",users = users)
    except Exception as e:
        print("Error: ", e)


@app.route('/user-form/<action>',methods=["GET"])
def user_form(action):
    if action == 'add':
        return render_template("users/userForm.html",action=action)
    elif action == 'edit':

        email = request.args.get('email')
        if not email:
            return render_template('404.html')
        
        user = get_user_by_email(email)

        if not user:
            return render_template('404.html')
        
        return render_template("users/userForm.html",action=action,user = user)
    
@app.route('/submit-user/<action>',methods=["POST"])
def submit_user(action):
    try:
        user_data={
        'first_name' : request.form.get('first_name'),
        'last_name' : request.form.get('last_name'),
        'contact': request.form.get('contact'),
        'email' : request.form.get('email'),
        'upwork_profile' : request.form.get('upwork_profile'),
        'title' : request.form.get('title'),
        'hourly_rate' : request.form.get('hourly_rate'),
        'milestone_rate' : request.form.get('milestone_rate'),
        'connects_balance' : request.form.get('connects_balance')
        }

        print(user_data)

        if action=='add':
            create_user(user_data)
        elif action=='edit':
            edit_user(user_data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('users')
        return response
    except Exception as e:
        return str(e),500

    

