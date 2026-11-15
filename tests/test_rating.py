from lib.rating import Rating

def test_rating_initialises_with_correct_attributes():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    assert rating.user_id == 1
    assert rating.tea_id == 2
    assert rating.flavour == 4.5
    assert rating.smell == 3.5
    assert rating.strength == 4.0
    assert rating.overall == 4.5
    assert rating.comment == "Really enjoyed this tea!"

def test_rating_id_defaults_to_none():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    assert rating.rating_id is None

def test_rating_comment_defaults_to_none():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5)
    assert rating.comment is None

def test_two_ratings_with_same_attributes_are_equal():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    rating2 = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    assert rating == rating2

def test_two_ratings_with_different_attributes_are_not_equal():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    rating2 = Rating(
        1, 1, 1, 1, 1, 1, "Really hated this tea!")
    assert rating != rating2

def test_rating_repr_returns_correct_string():
    rating = Rating(
        1, 2, 4.5, 3.5, 4.0, 4.5, "Really enjoyed this tea!")
    assert repr(rating) == "Rating(user:1, tea:2, flavour:4.5, smell:3.5, strength:4.0, overall:4.5, comment:Really enjoyed this tea!)"