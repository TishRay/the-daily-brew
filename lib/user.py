class User():
    def __init__(self, username, password_hash, user_id=None):
        self.username = username
        self.password_hash = password_hash
        self.user_id = user_id

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __repr__(self):
            return f"User(id:{self.user_id}, username:{self.username})"