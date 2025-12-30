from flask import request
from access import group_required, in_session, user_group
from flask import Blueprint, render_template, session
from trips.model_trip import trips, dests, reg_dest, cargos, new_cargo, new_trip, boats, new_trip, new_cargo_trip, cargo_trips
from flask import request, redirect, url_for

blueprint_trip = Blueprint('trip_bp', __name__,
                        template_folder='templates')




@blueprint_trip.route('/', methods=['GET'])
@group_required
def trips_index():
    trip=trips()
    return render_template('trip_index.html', trips=trip.result, in_session=in_session(), user_group=user_group())

@blueprint_trip.route('/dest', methods=['GET'])
@group_required
def dests_index():
    dest=dests()
    return render_template('dest_index.html', trips=dest.result, in_session=in_session(), user_group=user_group())

@blueprint_trip.route('/cargo', methods=['GET'])
@group_required
def cargo_index():
    cargo=cargos()
    print(cargos())
    return render_template('cargo_index.html', cargos=cargo.result, in_session=in_session(), user_group=user_group())


@blueprint_trip.route('/reg_dest', methods=['POST', 'GET'])
@group_required
def reg_destination():
    if request.method == 'POST':
        status, error = reg_dest(request.form)
        if status:
            return redirect(url_for("trip_bp.dests_index"))
        return render_template('reg_dest.html', in_session=in_session(), user_group=user_group(), message=error)
    return render_template('reg_dest.html', in_session=in_session(), user_group=user_group())

@blueprint_trip.route('/reg_cargo', methods=['POST', 'GET'])
@group_required
def reg_cargo():
    types= [
    {'id': 'груз', 'type': 'груз'},
    {'id': 'автомобиль', 'type': 'автомобиль'}
    ]
    auto_types = [
        {'id': 'легковой', 'type': 'легковой'},
        {'id': 'грузовой', 'type': 'грузовой'}
    ]
    if request.method == 'POST':
        status, error = new_cargo(request.form)
        if status:
            return redirect(url_for("trip_bp.cargo_index"))
        return render_template('reg_cargo.html', types=types, auto_types=auto_types, in_session=in_session(), user_group=user_group(), message=error)
    return render_template('reg_cargo.html', types=types, auto_types=auto_types, in_session=in_session(), user_group=user_group())

@blueprint_trip.route('/reg_trip', methods=['POST', 'GET'])
@group_required
def reg_trip():
    dest=dests().result
    boat=boats().result
    if request.method == 'POST':
        status, error = new_trip(request.form)
        if status:
            return redirect(url_for("trip_bp.trips_index"))
        return render_template('reg_trip.html', dests=dest, boats=boat, in_session=in_session(), user_group=user_group(), message=error)
    return render_template('reg_trip.html', dests=dest, boats=boat, in_session=in_session(), user_group=user_group())

@blueprint_trip.route('/cargo_trip', methods=['POST', 'GET'])
@group_required
def reg_cargo_trip():
    if request.method == 'POST':
        status, error = new_cargo_trip(request.form)
        if status:
            return redirect(url_for("trip_bp.cargo_index"))
        return render_template('reg_cargo_trip.html', idcargo=request.form['idcargo'], trips=request.form['trip'], in_session=in_session(), user_group=user_group(), message=error)
    if request.args['trip'] =="None":
        trip = trips().result
    else:
        trip = cargo_trips(request.args['trip']).result
    return render_template('reg_cargo_trip.html', trips=trip, idcargo=request.args['idcargo'], in_session=in_session(), user_group=user_group())
