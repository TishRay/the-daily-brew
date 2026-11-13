class Tea():
    def __init__(self, name, day, id=None):
        self.name = name
        self.day = day
        self.id = id

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __repr__(self):
        return f"Tea(id:{self.id}, name:{self.name}, day:{self.day})"