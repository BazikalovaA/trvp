from functools import wraps

from flask import session, redirect, url_for, request, current_app, render_template


def in_session():
    if 'user_group' in session:
        user_role = session.get('user_group')
        message = f'Вы авторизованы как {user_role}'
        in_session=True

    else:
        message = 'Вам необходимо авторизоваться'
        in_session =False
    return in_session

def user_group():
    user_group=""
    if 'user_group' in session:
        user_group = session.get('user_group')
    return user_group

def login_required(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        if 'user_group' in session:
            return func(*args,**kwargs)
        else:
            return  redirect(url_for('main_page'))
    return wrapper

def group_required(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        if 'user_group' in session:
            user_role = session.get('user_group')
            user_request = request.endpoint
            print('request_endpoint=',user_request)
            user_bp = user_request.split('.')[0]
            access = current_app.config['db_access']
            if (user_role in access) and (user_bp in access[user_role] or user_request in access[user_role]):
                return func(*args,**kwargs)
            else:
                return render_template('No_access.html', message= "Не хватает прав доступа", in_session=in_session(), user_group=user_group())
        else:
            return redirect(url_for("main_page"))
    return wrapper