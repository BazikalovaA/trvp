from dataclasses import dataclass
from pymysql import OperationalError
from flask import current_app
from database.select import select_dict
from database.sql_provider import SQLProvider
import os


provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))

@dataclass
class ShipInfoResponse:
        result: tuple
        error_message: str
        status: bool

def get_employees():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'employees.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет сотрудников"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

def ships():
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'regs.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="В порту нет кораблей"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

def prichals():
    stat = True
    error_message = ""
    try:
        _sql = provider.get(
            'prichals.sql')
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message = "Нет информации о причалах"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message = err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

def get_ship(name_ship):
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'get_ship.sql', name=name_ship)
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="В порту нет кораблей c таким именем"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

def get_prichal(type):
    stat=True
    error_message=""
    try:
        _sql = provider.get(
            'get_prichal.sql', type=type)
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result) == 0):
            stat = False
            error_message="Нет информации о причале такого типа"
    except (KeyError, OperationalError) as err:
        result = ()
        stat = False
        error_message=err
    return ShipInfoResponse(result, error_message=error_message, status=stat)


def get_tabel(id=0):
    stat = True
    error_message = ""
    if id==0:
        try:
            _sql = provider.get(
                'get_all_tabel.sql')
            print(_sql)
            result = select_dict(current_app.config['db_config'], _sql)
            if (len(result) == 0):
                stat = False
                error_message = "Табель пуст"
        except (KeyError, OperationalError) as err:
            result = ()
            stat = False
            error_message = err
    else:
        try:
            _sql = provider.get(
            'get_loader_tabel.sql', id=id)
            result = select_dict(current_app.config['db_config'], _sql)
            if (len(result) == 0):
                stat = True
                error_message = "Нет информации о работах сотрудника"
                result=()
        except (KeyError, OperationalError) as err:
            result = ()
            stat = False
            error_message = err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

def get_teams(id=0):
    stat = True
    error_message = ""
    if id==0:
        try:
            _sql = provider.get(
                'get_all_teams.sql')
            print(_sql)
            result = select_dict(current_app.config['db_config'], _sql)
            if (len(result) == 0):
                stat = False
                error_message = "Нет информации о бригдах"
        except (KeyError, OperationalError) as err:
            result = ()
            stat = False
            error_message = err
    else:
        try:
            _sql = provider.get(
                'get_loader_teams.sql', id=id)
            result = select_dict(current_app.config['db_config'], _sql)
            if (len(result) == 0):
                stat = True
                error_message = "Нет информации о работах сотрудника"
                result = ()
        except (KeyError, OperationalError) as err:
            result = ()
            stat = False
            error_message = err
    return ShipInfoResponse(result, error_message=error_message, status=stat)

