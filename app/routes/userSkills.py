from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.userSkillServices import create_skill,get_skill_by_email_and_version,get_skill_by_email,edit_skill
from app.services.skillServices import get_skills

@app.route('/user-skills',methods=["GET"])
@login_required
@role_required('Admin')
def user_skills():
    try:
        email = request.args.get('email')

        if not email:
            return render_template('404.html')
        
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
        return render_template('404.html')
    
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
            return render_template('404.html')

        skill = get_skill_by_email_and_version(email,version)

        if not skill:
            return render_template('404.html')
        
        return render_template("userSkills/userSkillsForm.html",action=action,email = email,skill = skill,options=skill_versions)
    

@app.route('/submit-user-skill/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_user_skill(action):
    try:
        data={
            'email' : request.form.get('email'),
            'skill_version' : request.form.get('skill_version'),
            'proficiency': request.form.get('proficiency'),
            }

        print(data,"data posted")
        if action=='add':
            
            create_skill(data)
        elif action=='edit':
            
            edit_skill(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('user_skills', email=data['email'])
        return response
    except Exception as e:
        return str(e),500

    
