from flask import Blueprint, session, render_template

blueprint_logout = Blueprint('logout_bp',__name__,template_folder='templates')

@blueprint_logout.route('/')
def logout_index():
    session.clear()
    return render_template('logout_page.html')

