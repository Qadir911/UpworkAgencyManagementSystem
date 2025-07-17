from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.userSkillServices import create_skill,get_skill_by_email_and_version,get_skill_by_email,delete_user_skill
from app.services.skillServices import get_skills

@app.route('/user-skills',methods=["GET"])
@login_required
@role_required('Admin')
def user_skills():
    try:
        email = request.args.get('email')

        if not email:
            print('email not found')
        
        skills = get_skill_by_email(email)
        print(skills,"skillsbyemail")
        return render_template("userSkills/userSkills.html",skills = skills,email = email)
    except Exception as e:
        print("Error: ", e)


@app.route('/user-skill-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def user_skill_form(action):
    email = request.args.get('email')

    if not email:
        print('email not found')
    
    skills = get_skills()
    print(skills,"Skills")
    skill_versions=[]
    for skill in skills:
        skill_versions.append(skill['skill_version'])
 
        
    if action == 'add':
        return render_template("userSkills/userSkillsForm.html",action=action,email = email,options=skill_versions)
    
    elif action == 'edit':

        version = request.args.get('version')

        if not version:
            print('version not found')

        skill = get_skill_by_email_and_version(email,version)

        if not skill:
            print('skill not found')
        
        return render_template("userSkills/userSkillsForm.html",action=action,email = email,skill = skill,options=skill_versions)
    

@app.route('/submit-user-skill/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_user_skill(action):
    try:
        data={
            'email' : request.form.get('email'),
            'skill_version' : request.form.get('skill_version'),
            }

        print(data,"data posted")

        if action=='add':
            found_skill = get_skill_by_email_and_version(data['email'],data['skill_version'])
            print(found_skill)
            if not found_skill:   
                create_skill(data)
            elif found_skill['deleted']=='Yes':
                delete_user_skill(data['email'],data['skill_version'],"No")
            else:
                print("Skill already exists")
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('user_skills', email=data['email'])
        return response
    except Exception as e:
        print(e)
        return str(e),500

    
@app.route('/delete-user-skill',methods=["POST"])
@login_required
@role_required('Admin')
def delete_user_skill_route():
    try:
        data={
        'owner_email' : request.form.get('owner_email'),
        'skill_version' : request.form.get('skill_version')
        }

        print(data,"data posted in delete form")

        #add validation
        delete_user_skill(data['owner_email'],data['skill_version'],"Yes")

        response = make_response('',204)
        response.headers['HX-Redirect'] =url_for('user_skills', email=data['owner_email'])
        return response
    except Exception as e:
        print(e)
        return str(e),500

    
