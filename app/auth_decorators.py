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
            if user_role not in allowed_roles:
                abort(403)
            
            return f(*args,**kwargs)
        return decorated_function
    return decorator

