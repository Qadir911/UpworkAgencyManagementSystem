from flask import Flask, render_template, request,make_response,url_for
from app import app
from app.auth_decorators import login_required, role_required
from app.services.budgetRulesServices import get_rules,get_rule_by_id,create_rule,edit_rule

@app.route('/budget-rules',methods=["GET"])
@login_required
@role_required('Admin')
def budget_rules():
    try:
        rules = get_rules()
        return render_template("budget/budgetRules.html",rules = rules)
    except Exception as e:
        print("Error: ", e)

@app.route('/budget-rules-form/<action>',methods=["GET"])
@login_required
@role_required('Admin')
def budget_rules_form(action):
    
    if action == 'add':
        return render_template("budget/budgetRulesForm.html",action=action)
    
    elif action == 'edit':

        rule_id = request.args.get('rule_id')
        if not rule_id:
            return render_template('404.html')
        
        budget_rule = get_rule_by_id(rule_id)
        if not budget_rule:
            return render_template('404.html')
        
        return render_template("budget/budgetRulesForm.html",action=action,rule=budget_rule)


    
@app.route('/submit-budget-rule/<action>',methods=["POST"])
@login_required
@role_required('Admin')
def submit_budget_rule(action):
    try:
        connects=request.form.get('connects')
        min_hourly_rate= request.form.get('min_hourly_rate')
        max_budget= request.form.get('max_budget')
        client_payment_history= request.form.get('client_payment_history')

        data = {
        'client_rating_threshold': request.form.get('client_rating_threshold'),
        'connects': int(connects) if connects else None,
        'min_hourly_rate': float(min_hourly_rate) if min_hourly_rate else None,
        'max_budget': float(max_budget) if max_budget else None,
        'category': request.form.get('category'),
        'client_type': request.form.get('client_type'),
        'status': request.form.get('status'),
        'billing_type': request.form.get('billing_type'),
        'expected_by': request.form.get('expected_by'),
        'expertise_level': request.form.get('expertise_level'),
        'client_payment_verification': request.form.get('client_payment_verification'),
        'client_payment_history': float(client_payment_history) if client_payment_history else None,
        'skills_required': request.form.get('skills_required'),

        }
        print(data,"check data")
        
        if action == 'add':
            create_rule(data)
        elif action == 'edit':
            rule_id  = request.args.get('rule_id')
            if not rule_id:
                render_template('404.html')
            edit_rule(data,rule_id)
        else:
            return render_template('404.html')
        
        response = make_response('',204)
        response.headers['HX-Redirect'] = url_for('budget_rules')
        return response

    except Exception as e:
        return str(e),500

    

