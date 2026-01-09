from .parser import parse

class Executor:
    def __init__(self, db):
        self.db = db

    def execute(self, sql):
        parsed = parse(sql)

        if parsed[0] == "CREATE":
            _, name, columns, pk = parsed
            self.db.create_table(name, columns, pk)
            return f"Table {name} created"

        if parsed[0] == "INSERT":
            _, name, values = parsed
            table = self.db.table(name)
            row = dict(zip(table.columns.keys(), values))
            table.insert(row)
            return "Row inserted"

        if parsed[0] == "SELECT":
            _, name = parsed
            return self.db.table(name).rows
