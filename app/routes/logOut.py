from flask import redirect, session, url_for
from app import app

@app.route('/logout')
def log_out():
    session.clear()
    return redirect(url_for('login'))