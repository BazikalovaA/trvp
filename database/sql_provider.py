import os
from string import Template


class SQLProvider:
    def __init__(self, file_path):
        self.scripts = dict()
        for file in os.listdir(file_path):
            with open(f'{file_path}/{file}') as fp:
                _sql = fp.read()
                self.scripts[file] = Template(_sql)
    def get(self, file, **kwargs):
        sql = self.scripts[file].substitute(**kwargs)
        return sql
