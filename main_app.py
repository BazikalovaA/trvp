import os

from flask import Flask, render_template, current_app, request, session
import json
from access import in_session, user_group
from reg.route import blueprint_reg_ship
from model.route import blueprint_regs, blueprint_query, blueprint_tabel
from auth_bp.auth_route import blueprint_auth, blueprint_reg
from reports.route import blueprint_report
from trips.route import blueprint_trip
from auth_bp.user import route_user, reg_user, check_hash_for_password



app = Flask(__name__)

app.secret_key = 'You will never guess'

app.register_blueprint(blueprint_auth, url_prefix='/auth')
app.register_blueprint(blueprint_reg, url_prefix='/reg')
app.register_blueprint(blueprint_regs, url_prefix='/regs')
app.register_blueprint(blueprint_reg_ship, url_prefix='/reg_ship')
app.register_blueprint(blueprint_query, url_prefix='/query')
app.register_blueprint(blueprint_tabel, url_prefix='/tabel')
app.register_blueprint(blueprint_report, url_prefix='/reports')
app.register_blueprint(blueprint_trip, url_prefix='/trips')
# Передаем путь до папки в запросами
with open("data/db_config.json") as f:
    app.config['db_config'] = json.load(f)

with open('data/db_access.json') as f:
    app.config['db_access'] = json.load(f)



@app.route('/')
def main_page():
    print("Главная страница")
    return render_template('main_page.html', in_session=in_session(), user_group=user_group())
    #return render_template('exit_page.html', message=message)

@app.route('/exit')
def exit_func():
    session.clear()
    return render_template('exit_page.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001)