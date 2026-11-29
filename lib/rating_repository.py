from lib.rating import Rating

class RatingRepository():
    def __init__(self, connection):
        self._connection = connection

    def find(self, rating_id):
        rows = self._connection.execute(
            "SELECT * FROM ratings WHERE rating_id = %s", [rating_id]
        )
        if not rows:
            return None
        row = rows[0]
        return Rating(row["user_id"], row["tea_id"], row["flavour"], row["smell"], row["strength"], row["overall"], row["comment"], row["rating_id"])

    def find_by_user(self, user_id):
        rows = self._connection.execute(
            "SELECT * FROM ratings WHERE user_id = %s", [user_id]
        )
        if not rows:
            return None
        ratings = []
        for row in rows:
            rating = Rating(row["user_id"], row["tea_id"], row["flavour"], row["smell"], row["strength"], row["overall"], row["comment"], row["rating_id"])
            ratings.append(rating)
        return ratings

    def find_by_tea(self, tea_id):
        rows = self._connection.execute(
            "SELECT * FROM ratings WHERE tea_id = %s", [tea_id]
        )
        if not rows:
            return None
        ratings = []
        for row in rows:
            rating = Rating(row["user_id"], row["tea_id"], row["flavour"], row["smell"], row["strength"], row["overall"], row["comment"], row["rating_id"])
            ratings.append(rating)
        return ratings

    def create(self, user_id, tea_id, flavour, smell, strength, overall, comment=None):
        self._connection.execute(
            "INSERT INTO ratings (user_id, tea_id, flavour, smell, strength, overall, comment) " \
            "VALUES (%s, %s, %s, %s, %s, %s, %s)", 
            [user_id, tea_id, flavour, smell, strength, overall, comment]
        )
        return None

    def update(self, rating_id, flavour, smell, strength, overall, comment):
        self._connection.execute(
            f"UPDATE ratings SET flavour = %s, smell =  %s, strength = %s, overall = %s, comment = %s WHERE rating_id = %s",
            [flavour, smell, strength, overall, comment, rating_id]
        )
        return None

    def find_by_user_and_tea(self, user_id, tea_id):
        rows = self._connection.execute(
            "SELECT * FROM ratings WHERE user_id = %s AND tea_id = %s", [user_id, tea_id]
        )

        if not rows:
            return None

        row = rows[0]

        return Rating(
            row["user_id"],
            row["tea_id"],
            row["flavour"],
            row["smell"],
            row["strength"],
            row["overall"],
            row["comment"],
            row["rating_id"]
        )

    def find_other_ratings(self, tea_id, user_id):
        return self._connection.execute(
            """
            SELECT ratings.*, users.username
            FROM ratings
            JOIN users ON ratings.user_id = users.user_id
            WHERE ratings.tea_id = %s
            AND ratings.user_id != %s
            ORDER BY users.username
            """,
            [tea_id, user_id]
        )

    def average_rating(self, tea_id):
        rows = self._connection.execute(
            """
            SELECT AVG(overall) AS average,
                COUNT(*) AS total
            FROM ratings
            WHERE tea_id = %s
            """,
            [tea_id]
        )

        return rows[0]