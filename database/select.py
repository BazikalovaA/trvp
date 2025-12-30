from pymysql import OperationalError

from database.DBcm import DBContextManager


def select_list(db_config: dict, _sql):
    with (DBContextManager(db_config) as cursor):
        if cursor is None:
            raise ValueError('[ERROR] Курсор не создан')
        else:
            try:
                cursor.execute(_sql)
                result = cursor.fetchall()
                print("aa", result)
                schema = []
                for item in cursor.description:
                    schema.append(item[0])
                return result, schema
            except:
                print("aaaa")
                result=()
                schema=[]
                return result, schema


def select_dict(db_config, _sql):
    result, schema = select_list(db_config, _sql)
    print(result)
    print("asdd", result)
    result_dict = []
    for item in result:
        result_dict.append(dict(zip(schema, item)))
    print("sdf", result_dict)
    return result_dict
