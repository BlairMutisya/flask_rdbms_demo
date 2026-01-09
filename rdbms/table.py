class Table:
    def __init__(self, name, columns, primary_key=None, unique_keys=None):
        self.name = name
        self.columns = columns
        self.primary_key = primary_key
        self.unique_keys = unique_keys or set()
        self.rows = []

    def insert(self, row):
        if self.primary_key:
            for r in self.rows:
                if r[self.primary_key] == row[self.primary_key]:
                    raise Exception("Primary key violation")

        for key in self.unique_keys:
            for r in self.rows:
                if r[key] == row[key]:
                    raise Exception("Unique constraint violation")

        self.rows.append(row)
