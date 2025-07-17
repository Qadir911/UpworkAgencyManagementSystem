from flask import jsonify
from app import app
from app.services.userServices import get_users
from app.services.jobServices import get_jobs
from app.services.projectServices import get_projects
from app.services.proposalServices import get_proposals
from app.services.skillServices import get_skills
from app.services.taskServices import get_tasks
from app.services.budgetRulesServices import get_rules

@app.route('/api/users', methods=["GET"])
def api_get_users():
    try:
        users = get_users()
        return jsonify(users), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/jobs',methods=["GET"])
def api_get_jobs():
    try:
        jobs = get_jobs()
        return jsonify(jobs), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/projects',methods=["GET"])
def api_get_projects():
    try:
        projects = get_projects()
        return jsonify(projects), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/proposals',methods=["GET"])
def api_get_proposals():
    try:
        proposals = get_proposals()
        return jsonify(proposals), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/skills',methods=["GET"])
def api_get_skills():
    try:
        skills = get_skills()
        return jsonify(skills), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tasks',methods=["GET"])
def api_get_tasks():
    try:
        tasks = get_tasks()
        return jsonify(tasks), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500        

@app.route('/api/budget-rules',methods=["GET"])
def api_get_rules():
    try:
        rules = get_rules()
        return jsonify(rules), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500