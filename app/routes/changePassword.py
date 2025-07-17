from flask import render_template, request, redirect, url_for, session, flash

@app.route('/change-password', methods=['GET', 'POST'])
def change_password():
    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        # Dummy validation (replace with real service logic)
        if new_password != confirm_password:
            return render_template('login/change_password.html', error="New passwords do not match.")
        
        # Example: use a service like update_password(email, current_password, new_password)
        success = True  # Change this to your logic
        
        if success:
            return redirect(url_for('login'))
        else:
            return render_template('login/change_password.html', error="Current password incorrect.")

    return render_template('login/change_password.html')
