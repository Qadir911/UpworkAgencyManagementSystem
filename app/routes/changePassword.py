from flask import render_template, request, redirect, url_for, session
from app import app
from app.services.userServices import get_user_by_email, edit_password

@app.route('/change-password', methods=['GET', 'POST'])
def change_password_route():
    print("Route hit")
    print("Session data:", dict(session))

    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        email = session.get('email')
        print("Email:", email)

        if not email:
            return redirect(url_for('login'))  # if session expired or not logged in

        user = get_user_by_email(email)
        if not user:
            return render_template('change_password.html', error="User not found.")

        if user['password'] != current_password:
            return render_template('change_password.html', error="Incorrect current password.")

        if new_password != confirm_password:
            return render_template('change_password.html', error="New passwords do not match.")

        edit_password(email, new_password)  # This must update DB
        print("Password updated.")

        # Redirect based on role
        role = user.get('role')
        if role == 'Admin':
            return redirect(url_for('jobs'))
        elif role == 'Manager':
            return redirect(url_for('projects'))
        elif role == 'User':
            return redirect(url_for('tasks'))
        else:
            return redirect(url_for('login'))

    return render_template('change_password.html')
