from flask import request, redirect, url_for
from access import group_required, in_session, user_group
from flask import Blueprint, render_template
from model.model_ship import ships, prichals
from reg.model import reg_ship, loaders, ships_out, reg_team

blueprint_reg_ship = Blueprint('reg_ship_bp', __name__,
                        template_folder='templates')

@blueprint_reg_ship.route('/enter', methods=['POST', 'GET'])
@group_required
def reg_ship_index():
    if request.method == 'POST':
        status, error = reg_ship(request.form)
        if status:
            return redirect(url_for("query_bp.regs_index"))
        return render_template('reg_ship.html', ships=ships_out(), prichals=prichals().result, in_session=in_session(), user_group=user_group(), message=error)
    return render_template('reg_ship.html', ships=ships_out(), prichals=prichals().result, in_session=in_session(), user_group=user_group())

@blueprint_reg_ship.route('/team', methods=['POST', 'GET'])
@group_required
def reg_team_index():
    if request.method == 'POST':
        status, error = reg_team(request.form, request.form.getlist('loaders'))
        if status:
            return redirect(url_for("query_bp.teams_all_index"))
        return render_template('reg_team.html', ships=ships().result, loaders=loaders(), in_session=in_session(), user_group=user_group())
    return render_template('reg_team.html', ships=ships().result, loaders=loaders(), in_session=in_session(), user_group=user_group())

@blueprint_reg_ship.route('/', methods=['GET'])
@group_required
def reg_menu():
    return render_template('reg_menu.html', in_session=in_session(), user_group=user_group())