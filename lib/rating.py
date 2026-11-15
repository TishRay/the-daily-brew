class Rating():
    def __init__(self, user_id, tea_id, flavour, smell, strength, overall, comment=None, rating_id=None):
        self.user_id = user_id
        self.tea_id = tea_id
        self.flavour = flavour
        self.smell = smell
        self.strength = strength
        self.overall = overall
        self.comment = comment
        self.rating_id = rating_id

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Rating(user:{self.user_id}, tea:{self.tea_id}, flavour:{self.flavour}, smell:{self.smell}, strength:{self.strength}, overall:{self.overall}, comment:{self.comment})"