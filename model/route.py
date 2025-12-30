from flask import request
from access import group_required, in_session, user_group
from flask import Blueprint, render_template, session
from model.model_ship import ships, get_tabel, get_teams, get_employees


blueprint_regs = Blueprint('regs_bp', __name__,
                        template_folder='templates')

blueprint_query = Blueprint('query_bp', __name__,
                        template_folder='templates')
blueprint_tabel = Blueprint('tabel_bp', __name__,
                        template_folder='templates')


@blueprint_query.route('/regs', methods=['GET'])
@group_required
def regs_index():
    regs=ships()
    return render_template('regs.html', ships=regs.result, in_session=in_session(), user_group=user_group())


@blueprint_query.route('/tabel', methods=['GET'])
@group_required
def tabel_index():
    result = get_tabel(session['user_id'])
    if result.status:
        return render_template('loader_tabel.html', tabel=result.result, in_session=in_session(), user_group=user_group(), message=result.error_message)
    return render_template('err.html', tabel=result.result, in_session=in_session(),
                               user_group=user_group(), message=result.error_message)

@blueprint_query.route('/tabel_dir', methods=['GET', 'POST'])
@group_required
def tabel_dir_index():
    if request.method == 'POST':
        user_input_data = request.form
        result = get_tabel(user_input_data['id'])
        return render_template('loader_tabel.html', tabel=result.result, in_session=in_session(),
                                   user_group=user_group(), message=result.error_message)
    result = get_employees()
    return render_template('tabel_dir.html', employees=result.result, in_session=in_session(),
                               user_group=user_group(),
                               message=result.error_message)

@blueprint_query.route('/teams', methods=['GET'])
@group_required
def teams_index():
    result = get_teams(session['user_id'])
    if result.status:
        return render_template('loader_teams.html', teams=result.result, in_session=in_session(),
                               user_group=user_group(), message=result.error_message)
    else:
        return render_template('err.html', tabel=result.result, in_session=in_session(),
                               user_group=user_group(), message=result.error_message)


@blueprint_query.route('/teams_dir', methods=['POST', 'GET'])
@group_required
def teams_dir_index():
    if request.method == 'POST':
        user_input_data = request.form
        result = get_teams(user_input_data['id'])
        return render_template('loader_teams.html', teams=result.result, in_session=in_session(), user_group=user_group(), message=result.error_message)
    result=get_employees()
    return render_template('teams_dir.html', employees=result.result, in_session=in_session(), user_group=user_group(),
                               message=result.error_message)

@blueprint_query.route('/teams_all', methods=['GET'])
@group_required
def teams_all_index():
    result=get_teams()
    return render_template('loader_teams.html', teams=result.result, in_session=in_session(), user_group=user_group(),
                               message=result.error_message)

@blueprint_query.route('/tabel_all', methods=['GET'])
@group_required
def tabel_all_index():
    result=get_tabel()
    return render_template('loader_tabel.html', tabel=result.result, in_session=in_session(), user_group=user_group(),
                               message=result.error_message)

@blueprint_query.route('/', methods=['GET'])
@group_required
def query_menu():
    return render_template('query_menu.html', in_session=in_session(), user_group=user_group())
