from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.skillServices import create_skill,get_skills,get_skill_by_version,edit_skill

@app.route('/skills',methods=["GET"])
@login_required
@role_required('Admin')
def skills():
    try:
        skills = get_skills()
        print(skills)
        return render_template("skills/skills.html",skills = skills)
    except Exception as e:
        print("Error: ", e)


@app.route('/skill-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def skill_form(action):
    if action == 'add':
        return render_template("skills/skillForm.html",action=action)
    elif action == 'edit':

        skill_version = request.args.get('skill_version')

        if not skill_version:
            return render_template('404.html')
        
        skill = get_skill_by_version(skill_version)

        if not skill:
            return render_template('404.html')
        
        return render_template("skills/skillForm.html",action=action,skill = skill)
    

@app.route('/submit-skill/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_skill(action):
    try:
        data={
        'skill_version' : request.form.get('skill_version'),
        'category' : request.form.get('category'),
        'sub_category': request.form.get('sub_category'),
        'old_skill_version': request.form.get('old_skill_version'),
        }

        print(data,"data posted")
        if action=='add':
            create_skill(data)
        elif action=='edit':
            edit_skill(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('skills')
        return response
    except Exception as e:
        return str(e),500

    
