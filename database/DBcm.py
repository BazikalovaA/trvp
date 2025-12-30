from pymysql import connect
import pymysql.err


class DBContextManager:

    def __init__(self, db_config: dict):
        self.conn = None
        self.cursor = None
        self.config = db_config

    def __enter__(self):
        try:
            #  Ошибки подключения
            #  Ошибки создания курсора
            self.conn = connect(**self.config)
            self.cursor = self.conn.cursor()
            return self.cursor
        except Exception as err:
            if err.args[0] == 1045:
                print(
                    "[ERROR] - Доступ к базе данный запрещен, неправильное имя пользователя или пароль")
                return None
            if err.args[0] == 1049:
                print(
                    "[ERROR] - База данных не найдена или её не существует)")
                return None
            if err.args[0] == 2003:
                print(
                    "[ERROR] - Не удается подключится к MySQL серверу")
                return None
            if err.args[0] == 1146:
                print("[ERROR] - Таблица не существует")
                return None
            else:
                print(err.args)
            print("[vv")
            return None

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            if exc_val.args[0] == 1146:
                print("[ERROR] - Выбранная таблица не существует или не найдена")
            if exc_val.args[0] == 1054:
                print("[ERROR] - Неизвестное имя столбца в списке полей")
            print(exc_val)
        if self.cursor:
            if exc_type:
                self.conn.rollback()
            else:
                self.conn.commit()
            self.cursor.close()
            self.conn.close()

        return True
