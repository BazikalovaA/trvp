from dataclasses import dataclass
from base64 import b64encode
from pymysql import OperationalError
from flask import current_app, session
from database.select import select_dict
from database.sql_provider import SQLProvider
from database.DBcm import DBContextManager
import os
import hashlib
import json
import requests
provider = SQLProvider(os.path.join(os.path.dirname(__file__), 'sql'))
from flask import Blueprint
import pymysql
@dataclass
class UserInfoResponse:
        result: tuple
        error_message: str
        status: bool

def avtorization(group, id):
    session['user_group'] = group
    session['user_id'] = id

def create_basic_auth_token(login,password):
    credentials_b64 = b64encode(f'{login}:{password}'.encode('ascii')).decode('ascii')
    token = f'Basic {credentials_b64}'
    return token

def generate_hash_for_password(password):
    salt = os.urandom(32)
    hash_key = hashlib.pbkdf2_hmac(hash_name='sha256', password=password.encode('ascii') ,salt=salt ,iterations=1000,dklen=32)
    return hash_key.hex() ,salt.hex()

def check_hash_for_password(password, salt):
    hash_key = hashlib.pbkdf2_hmac(hash_name='sha256', password=password.encode('ascii'), salt=bytes.fromhex(salt), iterations=1000,
                                   dklen=32)
    return hash_key.hex()


def check_user(user_input_data):

    user_result = route_user(user_input_data)
    stat=True
    message=""
    if user_result.status:
        right_hash = check_hash_for_password(user_input_data['password'], user_result.result[0]['salt'])
        if right_hash == user_result.result[0]['hash']:
            avtorization(user_result.result[0]['user_group'], user_result.result[0]['id'])
            print("Аутентификация выполнена")
        else:
            message = "Неправильное имя или пароль"
            stat=False
    else:
        message = "Неправильное имя или пароль"
        stat=False
    return stat, message

def reg_user(user_input_data):
    p, s=generate_hash_for_password(user_input_data['password_1'])
    status=True
    _sql = provider.get(
            'registration.sql', login=user_input_data['login'], hash=p, salt=s, user_group="admin")
    with (DBContextManager(current_app.config['db_config']) as cursor):
        if cursor is None:
            raise ValueError('[ERROR] Курсор не создан')
        else:
            try:
                cursor.execute(_sql)
            except (KeyError, OperationalError) as err:
                status=False
                print(err)
    if status:
        return 'Пользователь зарегистрирован'
    else:
        return 'Ошибка подключения к БД'

def route_user(user_input_data):
    error_message = ''
    stat=True
    try:
        _sql = provider.get(
            'get_user.sql', login=user_input_data['login'])
        result = select_dict(current_app.config['db_config'], _sql)
        if (len(result)==0):
            stat = False
    except (KeyError, OperationalError) as err:
        result = ()
        stat=False
    return UserInfoResponse(result, error_message=error_message, status=stat)


def valid_reg(user_input_data):
    user_result = route_user(user_input_data)
    status=False
    if user_result.status:
        return status, "Пользователь с таким именем уже существует"
    if user_input_data['password_1'] == user_input_data['password_2']:
        message=reg_user(user_input_data)
        status=True
    else:
        message="Пароли не совпадают"
    return status, message

def reg_index_func(user_input_data):
    message=""
    stat=True
    is_internal = True if user_input_data.get('is_internal', '') == 'on' else False
    if not is_internal:
        if user_input_data['password_1'] != user_input_data['password_2']:
            message = "Пароли не совпадают"
            stat = False
            return stat, message
        try:
            token = create_basic_auth_token(user_input_data['login'], user_input_data['password_1'])
        except Exception as e:
            message="Неверные данные"
            stat=False
        response = requests.get('http://127.0.0.1:5003/regUser',
                                    headers={'Authorization': token})
        response_json = response.json()
        if response_json['status'] == 200:
            stat=True
            message=""
        else:
            message = "Неверные данные"
            stat = False
    else:
        stat, message = valid_reg(user_input_data)
    return stat, message

def check_auth_proc(user_input_data):
    stat=True
    message=""
    is_internal = True if user_input_data.get('is_internal','') == 'on' else False
    if not is_internal:
        try:
            token=create_basic_auth_token(user_input_data['login'], user_input_data['password'])
        except Exception as e:
            message="Неправильно имя или пароль"
            stat=False
            return stat, message
        try:
            response = requests.get('http://127.0.0.1:5003/findUser',
                           headers={'Authorization': token})
        except:
            message="Не удалось подключиться к микросервису"
            stat=False
            return stat, message
        response_json = response.json()
        if response_json['status'] == 200:
            avtorization(response_json['user'][0]['user_group'], response_json['user'][0]['user_id'])
        else:
            message="Неправильно имя или пароль"
            stat=False
    else:
        stat, message=check_user(user_input_data)
    return stat, message