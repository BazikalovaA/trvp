from flask import Blueprint, render_template, request, redirect, url_for
from access import in_session, user_group, group_required
from reports.model import create_report, get_all_reports, get_cur_report, get_ship_reports, get_cur_ship_report, create_ship_report

blueprint_report = Blueprint('rep_bp',__name__,template_folder='templates')

@blueprint_report.route('/',methods=['POST','GET'])
def report_index():
    return render_template("report_menu.html", in_session=in_session(), user_group=user_group())



@blueprint_report.route('/create_report',methods=['POST', 'GET'])
@group_required
def create_report_index():
    if request.method == 'GET':
        return render_template('create_report.html', message="", in_session=in_session(), user_group=user_group())
    stat, message=create_report(request.form)
    if stat:
        return redirect(url_for('rep_bp.reports_all'))
    return render_template('create_report.html', in_session=in_session(), user_group=user_group(),
                                   message=message)


@blueprint_report.route('/all_reports',methods=['GET'])
@group_required
def reports_all():
    stat, message, result=get_all_reports()
    return render_template('all_reports.html', message=message, in_session=in_session(),
                               user_group=user_group(), reports=result)

@blueprint_report.route('/<int:Year>/<int:Mnth>', methods=['GET'])
@group_required
def report_cur(Year, Mnth):
    stat, message, result=get_cur_report(Year, Mnth)
    return render_template('current_report.html', message=message, in_session=in_session(),
                               user_group=user_group(), reports=result)

@blueprint_report.route('/all_ship_reports',methods=['GET'])
@group_required
def reports_ship_all():
    stat, message, result=get_ship_reports()
    return render_template('all_ship_reports.html', message=message, in_session=in_session(),
                               user_group=user_group(), reports=result)

@blueprint_report.route('ship/<int:Year>/<int:Mnth>', methods=['GET'])
@group_required
def report_ship_cur(Year, Mnth):
    stat, message, result=get_cur_ship_report(Year, Mnth)
    return render_template('current_ship_report.html', message=message, in_session=in_session(),
                               user_group=user_group(), reports=result)

@blueprint_report.route('/create_ship_report',methods=['POST', 'GET'])
@group_required
def create_report_ship_index():
    if request.method == 'GET':
        return render_template('create_ship_report.html', message="", in_session=in_session(), user_group=user_group())
    stat, message=create_ship_report(request.form)
    if stat:
        return redirect(url_for('rep_bp.reports_ship_all'))
    print(message)
    return render_template('create_ship_report.html', in_session=in_session(), user_group=user_group(),
                                   message=message)