from lib.tea import Tea


class TeaRepository:
    def __init__(self, connection):
        self._connection = connection

    def _build_tea(self, row):
        return Tea(
            name=row["tea_name"],
            day=row["day"],
            id=row["tea_id"],
            is_limited_edition=row["is_limited_edition"],
            description=row["description"],
            tea_type=row["tea_type"],
            contains_caffeine=row["contains_caffeine"],
            brew_time=row["brew_time"],
            temperature=row["temperature"],
            brew_time_without_milk=row["brew_time_without_milk"],
            milk=row["milk"],
            ingredients=row["ingredients"]
        )

    def all(self):
        rows = self._connection.execute(
            "SELECT * FROM teas ORDER BY day, tea_id"
        )
        return [self._build_tea(row) for row in rows]

    def find(self, tea_id):
        rows = self._connection.execute(
            "SELECT * FROM teas WHERE tea_id = %s",
            [tea_id]
        )

        if not rows:
            return None

        return self._build_tea(rows[0])

    def find_by_day(self, day):
        rows = self._connection.execute(
            "SELECT * FROM teas WHERE day = %s ORDER BY tea_id",
            [day]
        )
        return [self._build_tea(row) for row in rows]