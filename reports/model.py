

from flask import Blueprint, session

import requests


def create_report(user_input_data):
    if int(user_input_data['mnth'])>12:
        stat=False
        message="Некорректный номер месяца"
        return stat, message
    if len(user_input_data['year'])<4:
        stat=False
        message="Некорректный номер месяца"
        return stat, message
    try:
        response = requests.get('http://127.0.0.1:5005/newReport',
                                headers={'Month': user_input_data['mnth'], 'Year': user_input_data['year']})
    except:
        stat=False
        message="Не удаётся подключиться к микросервису"
        return stat, message
    response_json = response.json()
    if response_json['status'] == 200:
        message=response_json['status']
        stat=True
    else:
        stat=False
        message = response_json['message'][0]
    return stat, message

def create_ship_report(user_input_data):
    if int(user_input_data['mnth'])>12:
        stat=False
        message="Некорректный номер месяца"
        return stat, message
    if len(user_input_data['yer'])<4:
        stat=False
        message="Некорректный номер года"
        return stat, message
    try:
        response = requests.get('http://127.0.0.1:5005/newShipReport',
                                headers={'Month': user_input_data['mnth'], 'Year': user_input_data['yer']})
    except:
        stat=False
        message="Не удаётся подключиться к микросервису"
        return stat, message
    response_json = response.json()
    if response_json['status'] == 200:
        message=response_json['status']
        stat=True
    else:
        stat=False
        message = response_json['message'][0]
    return stat, message

def get_all_reports():
    try:
        response = requests.get('http://127.0.0.1:5005/allReports')
    except:
        message = "Не удаётся подключиться к микросервису"
        stat=False
        result=[]
        return stat, message, result
    response_json = response.json()
    stat=True
    message=response_json['message']
    return stat, message, response_json['result']

def get_cur_report(Year, Mnth):
    try:
        response = requests.get('http://127.0.0.1:5005/curReports', headers={'Mnth': str(Mnth), 'Year': str(Year)})
    except:
        stat=False
        message="Не удаётся подключиться к микросервису"
        result=[]
        return stat, message, result
    response_json = response.json()
    stat=True
    return stat, response_json['status'], response_json['result']

def get_ship_reports():
    try:
        response = requests.get('http://127.0.0.1:5005/allShipReports')
    except:
        message = "Не удаётся подключиться к микросервису"
        stat=False
        result=[]
        return stat, message, result
    response_json = response.json()
    stat=True
    message=response_json['message']
    return stat, message, response_json['result']

def get_cur_ship_report(Year, Mnth):
    try:
        response = requests.get('http://127.0.0.1:5005/curShipReports', headers={'Mnth': str(Mnth), 'Year': str(Year)})
    except:
        stat=False
        message="Не удаётся подключиться к микросервису"
        result=[]
        return stat, message, result
    response_json = response.json()
    stat=True
    return stat, response_json['status'], response_json['result']
