from functools import wraps
from flask import abort, redirect, session, url_for


def login_required(f):
    @wraps(f)
    def decorated_function(*args,**kwargs):
        if 'email' not in session:
            return redirect(url_for('login'))
        return f(*args,**kwargs)
    return decorated_function

def role_required(*allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args,**kwargs):
            if 'email' not in session:
                return redirect(url_for('login'))
            
            user_role = session.get('role')

            if user_role in allowed_roles:
                return f(*args,**kwargs)

            if user_role == 'Admin':
                return redirect(url_for('users'))
            elif user_role == 'Manager':
                return redirect(url_for('projects'))
            elif user_role == 'Team Member':
                return redirect(url_for('tasks'))
            else:
                return redirect(url_for('login')) 
            
            
        return decorated_function
    return decorator

