class Tea():
    def __init__(
    self,
    name,
    day,
    id=None,
    is_limited_edition=None,
    description=None,
    tea_type=None,
    contains_caffeine=None,
    brew_time=None,
    temperature=None,
    brew_time_without_milk=None,
    milk=None,
    ingredients=None
    ):
        self.name = name
        self.day = day
        self.id = id
        self.is_limited_edition = is_limited_edition
        self.description = description
        self.tea_type = tea_type
        self.contains_caffeine = contains_caffeine
        self.brew_time = brew_time
        self.temperature = temperature
        self.brew_time_without_milk = brew_time_without_milk
        self.milk = milk
        self.ingredients = ingredients

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __repr__(self):
        return f"Tea(id:{self.id}, name:{self.name}, day:{self.day})"