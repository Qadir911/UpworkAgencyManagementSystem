from app.auth_decorators import login_required, role_required
from app.services.jobServices import get_jobs
from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.services.proposalServices import create_proposal,get_proposals,get_proposal_by_email,edit_proposal
from app.services.userServices import get_users

@app.route('/proposals',methods=["GET"])
@login_required
@role_required('Admin')
def proposals():
    try:
        proposals = get_proposals()
        print(proposals)
        return render_template("proposals/proposals.html",proposals = proposals)
    except Exception as e:
        print("Error: ", e)
       


@app.route('/proposal-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def proposal_form(action):

    jobs = get_jobs()
    print(jobs)

    users = get_users()

    if action == 'add':
        return render_template("proposals/proposalForm.html",action=action,jobs=jobs,users=users)
    elif action == 'edit':

        owner_email = request.args.get('owner_email')
        print(owner_email)
        if not owner_email:
            return render_template('404.html')
        
        job_id = request.args.get('job_id')
        print(job_id)
        if not job_id:
            return render_template('404.html')
        
        proposal = get_proposal_by_email(owner_email,job_id)
        print(proposal)
        if not proposal:
            return render_template('404.html')
        
        return render_template("proposals/proposalForm.html",action=action,proposal = proposal,jobs=jobs,users=users)
    

@app.route('/submit-proposal/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_proposal(action):
    try:
        data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : request.form.get('job_id'),
        'date': request.form.get('date'),
        'content' : request.form.get('content'),
        }

        print(data,"data posted")

        if action=='add':
            create_proposal(data)
        elif action=='edit':
            edit_proposal(data)
        else:
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('proposals')
        return response
    except Exception as e:
        return str(e),500

    
