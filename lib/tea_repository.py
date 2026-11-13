from lib.tea import Tea

class TeaRepository():
    def __init__(self, connection):
        self._connection = connection

    def all(self):
        rows = self._connection.execute(
            "SELECT * FROM teas ORDER BY tea_id"
        )
        teas = []
        for row in rows:
            tea = Tea(row["tea_name"], row["day"], row["tea_id"])
            teas.append(tea)
        return teas
        
    def find(self, tea_id):
        rows = self._connection.execute(
            "SELECT * FROM teas WHERE tea_id = %s", [tea_id]
        )
        if not rows:
            return None
        row = rows[0]
        return Tea(row["tea_name"], row["day"], row["tea_id"])

    def find_by_day(self, day):
        rows = self._connection.execute(
            "SELECT * FROM teas WHERE day = %s ORDER BY tea_id", [day]
        )
        teas = []
        for row in rows:
            tea = Tea(row["tea_name"], row["day"], row["tea_id"])
            teas.append(tea)
        return teas