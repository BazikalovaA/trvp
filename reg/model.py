from dataclasses import dataclass
from pymysql import OperationalError
from flask import current_app
from database.select import select_dict
from database.sql_provider import SQLProvider
import os
from database.DBcm import DBContextManager
from model.model_ship import get_ship, get_prichal, get_employees
from flask import session

provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

def ships_out():
    try:
        _sql = provider.get(
            'ships_out.sql')
        result = select_dict(current_app.config['db_config'], _sql)
    except (KeyError, OperationalError) as err:
        result = ()
    return result

def loaders_out():
    try:
        _sql = provider.get(
            'loaders_out.sql')
        result = select_dict(current_app.config['db_config'], _sql)
    except (KeyError, OperationalError) as err:
        result = ()
    return result

def loaders():
    result=[]
    for loader in loaders_out():
        if loader['job']=="Грузчик":
            result.append(loader)
    return result

def reg_ship(user_input_data):
    stat=True
    error_message=""
    _sql = provider.get(
            'reg_ship.sql', enter_date=user_input_data['enter_date'], id_ship=user_input_data['ship'], id_s=1, id_prichal=user_input_data['prichal'])
    print(_sql)
    with (DBContextManager(current_app.config['db_config']) as cursor):
        if cursor is None:
            raise ValueError('[ERROR] Курсор не создан')
        else:
            try:
                cursor.execute(_sql)
            except (KeyError, OperationalError) as err:
                stat = False
                print(err)
                error_message=err

    return stat, error_message

def reg_team(user_input_data, load):
    stat = True
    error_message = ""
    for loader in load:
        print(loader)
        _sql = provider.get(
        'reg_team.sql', hours=user_input_data['hours'], number=user_input_data['number'], finish_date=user_input_data['finish_date'], start_date=user_input_data['start_date'], id_s=loader,
        id_regs=user_input_data['ship'])
        print(_sql)
        with (DBContextManager(current_app.config['db_config']) as cursor):
            if cursor is None:
                raise ValueError('[ERROR] Курсор не создан')
            else:
                try:
                    cursor.execute(_sql)
                except (KeyError, OperationalError) as err:
                    stat = False
                    print(err)
                    error_message = err
    return stat, error_message