from app.auth_decorators import login_required, role_required
from app.services.jobServices import get_jobs
from flask import Flask, jsonify, render_template, request,make_response,url_for
from app import app
from app.services.proposalServices import create_proposal,get_proposals,get_proposal_by_email,edit_proposal,delete_proposal
from app.services.userServices import get_users
from app.services.jobServices import edit_job_acceptance_status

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
    if not jobs:
        #add pop instead of 404 and redirect to main proposals page
        return render_template('404.html')
    print(jobs)

    users = get_users()
    if not users:
        #add pop instead of 404 and redirect to main proposals page
        return render_template('404.html')

    if action == 'add':
        return render_template("proposals/proposalForm.html",action=action,jobs=jobs,users=users)
    elif action == 'edit':

        owner_email = request.args.get('owner_email')
        print(owner_email)
        if not owner_email:
            #add validation and display pop up that owner email not found, redirect to main proposals page
            #dont redirect to 404
            return render_template('404.html')
        
        job_id = request.args.get('job_id')
        print(job_id)
        if not job_id:
            #add validation and display pop up that owner email not found, redirect to main proposals page
            #dont redirect to 404
            return render_template('404.html')
        
        proposal = get_proposal_by_email(owner_email,job_id)
        print(proposal)
        if not proposal:
            #add validation and display pop up that proposal not found, redirect to main proposals page
            #dont redirect to 404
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
        'acceptance_status': request.form.get('acceptance_status'),
        }

        print(data,"data posted")


        if action=='add':
            proposal_found = get_proposal_by_email(data['owner_email'], data['job_id'],"No")
            #add validation here to send a response to the front end to display that the proposal
            #can not be created/edited as the entry already exists
            #remove 404,just display pop up
            if proposal_found != None:
                del_proposal_found = get_proposal_by_email(data['owner_email'], data['job_id'],"Yes")
                if del_proposal_found != None:
                    response = edit_proposal(data)
                    delete_proposal(data['owner_email'],data['job_id'],"No")
                    if response['status']== 200:
                        #add validation
                        edit_job_acceptance_status(data['job_id'],data['acceptance_status'])

                return jsonify({'error': 'Proposal already exists for this user and job.'}), 400
            
            #add validation
            response = create_proposal(data)
            if response['status']== 200:
                #add validation
                edit_job_acceptance_status(data['job_id'],data['acceptance_status'])
            
            
        elif action=='edit':
            #add validation
            response = edit_proposal(data)
            if response['status']== 200:
                #add validation
                edit_job_acceptance_status(data['job_id'],data['acceptance_status'])
        else:
            #enter correct url for 404
            return render_template('404.html')

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('proposals')
        return response
    except Exception as e:
        return str(e),500

    

@app.route('/delete-proposal',methods=["POST"])
@login_required
@role_required('Admin')
def delete_proposal():
    try:
        data={
        'owner_email' : request.form.get('owner_email'),
        'job_id' : request.form.get('job_id'),
        }

        print(data,"data posted")

        proposal_found = get_proposal_by_email(data['owner_email'], data['job_id'])
        if proposal_found != None:
                return jsonify({'error': 'Proposal already exists for this user and job.'}), 400

        delete_proposal(data['owner_email'],data['job_id'],"Yes")

        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('proposals')
        return response
    except Exception as e:
        return str(e),500

    
