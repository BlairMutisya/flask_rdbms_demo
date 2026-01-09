import re

def parse(sql):
    sql = sql.strip().rstrip(";")

    if sql.upper().startswith("CREATE TABLE"):
        name = re.findall(r"CREATE TABLE (\w+)", sql, re.I)[0]
        cols = re.findall(r"\((.*)\)", sql)[0]

        columns = {}
        pk = None

        for col in cols.split(","):
            parts = col.strip().split()
            columns[parts[0]] = parts[1]
            if "PRIMARY" in col.upper():
                pk = parts[0]

        return ("CREATE", name, columns, pk)

    if sql.upper().startswith("INSERT"):
        name = re.findall(r"INTO (\w+)", sql, re.I)[0]
        values = re.findall(r"\((.*)\)", sql)[0]
        values = [v.strip().strip("'") for v in values.split(",")]
        return ("INSERT", name, values)

    if sql.upper().startswith("SELECT"):
        table = sql.split("FROM")[1].strip()
        return ("SELECT", table)

    raise Exception("Unsupported SQL")
