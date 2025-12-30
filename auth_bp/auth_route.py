from flask import Blueprint, session, render_template, request, redirect, url_for
from access import in_session, user_group
from auth_bp.user import reg_index_func, check_auth_proc

blueprint_auth = Blueprint('auth_bp',__name__,template_folder='templates')
blueprint_reg = Blueprint('reg_bp',__name__,template_folder='templates')

@blueprint_auth.route('/',methods=['POST','GET'])
def auth_index():
    if 'user_group' not in session:
        return render_template("login_page.html", in_session=in_session(), user_group=user_group())
    else:
        return redirect(url_for('main_page'))


@blueprint_auth.route('/check_auth',methods=['POST'])
def check_auth_index():
    stat, message = check_auth_proc(request.form)
    if stat:
        return redirect(url_for('main_page'))
    return render_template('login_page.html', message=message, in_session=in_session(), user_group=user_group())



@blueprint_reg.route('/',methods=['POST', 'GET'])
def reg_index():
    message=""
    if request.method=='POST':
        stat, message=reg_index_func(request.form)
        if stat:
            return redirect(url_for('auth_bp.auth_index'))
    return render_template('registration.html', message=message, in_session=in_session(), user_group=user_group())
