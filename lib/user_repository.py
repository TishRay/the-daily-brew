from lib.user import User

class UserRepository():
    def __init__(self, connection):
        self._connection = connection

    def find(self, user_id):
        rows = self._connection.execute(
            "SELECT * FROM users WHERE user_id = %s", [user_id]
        )
        if not rows:
            return None
        row = rows[0]
        return User(row["username"], row["password_hash"], row["user_id"])

    def find_by_username(self, username):
        rows = self._connection.execute(
            "SELECT * FROM users WHERE username = %s", [username]
        )
        if not rows:
            return None
        row = rows[0]
        return User(row["username"], row["password_hash"], row["user_id"])

    def add(self, username, password_hash):
        rows = self._connection.execute(
            "INSERT INTO users (username, password_hash) VALUES (%s, %s) RETURNING user_id",
            [username, password_hash]
            )
        user_id = rows[0]["user_id"]
        return user_id