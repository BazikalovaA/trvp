from dataclasses import dataclass
from pymysql import OperationalError
from flask import current_app
from database.select import select_dict
from database.sql_provider import SQLProvider
from database.DBcm import DBContextManager
import os


provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

@dataclass
class TripInfoResponse:
        result: tuple
        error_message: str
        status: bool

def trips():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'trip.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет назначенных рейсов"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return TripInfoResponse(result, error_message=error_message, status=stat)

def cargo_trips(trip):
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'cargo_trips.sql', trip=trip)
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет назначенных рейсов"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return TripInfoResponse(result, error_message=error_message, status=stat)

def dests():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'dests.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет пунктов назначения"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return TripInfoResponse(result, error_message=error_message, status=stat)

def cargos():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'cargo.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет грузов"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return TripInfoResponse(result, error_message=error_message, status=stat)

def boats():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'boat.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет паромов"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return TripInfoResponse(result, error_message=error_message, status=stat)

def reg_dest(user_input_data):
    stat=True
    error_message=""
    _sql = provider.get(
            'new_dest.sql', id_trip=user_input_data['id'], name=user_input_data['name'])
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

def new_cargo(user_input_data):
    stat=True
    error_message=""
    if 'auto_type' in user_input_data:
        auto_type = user_input_data['auto_type']
    else:
        auto_type = "Нет"

    _sql = provider.get(
            'new_cargo.sql', id=user_input_data['id'], name=user_input_data['name'], type=user_input_data['type'], auto_type=auto_type)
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

def new_trip(user_input_data):
    stat=True
    error_message=""
    print('user input data = ', user_input_data)
    _sql = provider.get(
            'new_trip.sql', id=user_input_data['id'], dest=user_input_data['dest'], boat=user_input_data['boat'])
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

def check_capacity(idtrip, idcargo):
    result_boat = ()
    stat_boat = True
    error_message_boat = ""
    result_cargo = ()
    stat_cargo = True
    error_message_cargo = ""
    result_cargo_one = ()
    stat_cargo_one = True
    error_message_cargo_one = ""
    try:
        _sql = provider.get(
            'boat_capacity.sql', id=idtrip)
        result_boat = select_dict(current_app.config['db_config'], _sql)
    except (KeyError, OperationalError) as err:
        result_boat = ()
        stat_boat = False
        error_message_boat=err
    try:
        _sql = provider.get(
            'cargo_capacity.sql', id=idtrip)
        result_cargo = select_dict(current_app.config['db_config'], _sql)
    except (KeyError, OperationalError) as err:
        result_cargo = ()
        stat_cargo = False
        error_message_cargo=err
    try:
        _sql = provider.get(
            'cargo_one_capacity.sql', id=idcargo)
        result_cargo_one = select_dict(current_app.config['db_config'], _sql)
    except (KeyError, OperationalError) as err:
        result_cargo_one = ()
        stat_cargo_one = False
        error_message_cargo_one=err
    if (stat_cargo_one)and(stat_cargo)and(stat_boat):
        sum_с=0
        sum_a=0
        cur_c=0
        cur_a=0
        if (result_cargo_one[0]['type']=='груз'):
            cur_c=1
        else:
            if result_cargo_one[0]['auto_type'] == 'легковой':
                cur_a = 1
            if result_cargo_one[0]['autotype'] == 'грузовой':
                cur_a=2
        boat_cargo_c=result_boat[0]['cargo_capacity']
        boat_auto_c = result_boat[0]['capacity']
        for cargo in result_cargo:
            if (cargo['type']=='груз'):
                sum_с+=1
            else:
                if (cargo['auto_type']=='легковой'):
                    sum_a+=1
                if (cargo['auto_type']=='грузовой'):
                    sum_a+=2
        if (boat_cargo_c-sum_с-cur_c>=0) and (boat_auto_c-sum_a-cur_a>=0):
            return True
        else:
            return False
    return True


def new_cargo_trip(user_input_data):
    stat=True
    error_message=""
    if (check_capacity(user_input_data['trip'], user_input_data['idcargo'])):
        _sql = provider.get(
            'cargo_trip.sql', id=user_input_data['idcargo'], trip=user_input_data['trip'])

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
    else:
        stat=False
        error_message="Паром польностью загружен"
    return stat, error_message

