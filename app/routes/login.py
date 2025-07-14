from flask import render_template, request, redirect, url_for, session
from app import app  # ✅ Import your existing Flask app instance

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Dummy authentication
        if username == 'admin' and password == 'admin':
            session['user'] = username
            return redirect(url_for('users'))  # ✅ match this to your actual route name
        else:
            return render_template('login/login.html', error="Invalid credentials")

    return render_template('login/login.html')