from .table import Table

class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, name, columns, primary_key=None, unique_keys=None):
        self.tables[name] = Table(name, columns, primary_key, unique_keys)

    def table(self, name):
        return self.tables[name]
