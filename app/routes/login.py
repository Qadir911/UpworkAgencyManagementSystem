from flask import render_template, request, redirect, url_for, session
from app import app
from app.services.loginServices import check_credentials,get_user_role
from flask import session, redirect, url_for
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = check_credentials(email,password)
        if user:
            relation = get_user_role(user['email'])
            session['email'] = user['email']
            session['role'] =  relation['role']
            return redirect(url_for('users'))
        else:
            return render_template('login/login.html', error="Invalid credentials")

    return render_template('login/login.html')



@app.route('/logout')
def logout():
    session.clear()  # Clears all session data
    return redirect(url_for('login'))

@app.route('/change-password', methods=['GET', 'POST'])
def change_password():
    if request.method == 'POST':
        # Validate and update password logic here
        pass
    return render_template('change_password.html')