from lib.rating import Rating
from lib.rating_repository import RatingRepository

def test_find_returns_rating_by_id(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    rating = repository.find(1)

    assert rating == Rating(
        1, 1, 4.5, 4.0, 3.5, 4.5, 'Lovely morning tea', 1)

def test_find_returns_none_when_rating_does_not_exist(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    rating = repository.find(67)
    assert rating == None

def test_find_by_user_returns_users_ratings(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    ratings = repository.find_by_user(1)
    assert ratings == [
        Rating(1, 1, 4.5, 4.0, 3.5, 4.5, 'Lovely morning tea',1),
        Rating(1, 2, 5.0, 4.5, 4.0, 5.0, 'Really refreshing',3)
    ]

def test_find_by_tea_returns_teas_ratings(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    ratings = repository.find_by_tea(1)
    assert ratings == [
        Rating(1, 1, 4.5, 4.0, 3.5, 4.5, 'Lovely morning tea',1),
        Rating(2, 1, 3.0, 4.0, 3.5, 3.5, 'Nice but not my favourite',2)
    ]

def test_add_creates_new_rating(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    repository.create(2, 5, 4.0, 4.0, 4.0, 4.0, 'Nice enough')
    assert repository.find(5) == Rating(2, 5, 4.0, 4.0, 4.0, 4.0, 'Nice enough', 5)

def test_update_changes_existing_rating(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = RatingRepository(db_connection)

    repository.update(1, 'flavour', 5.0)
    assert repository.find(1) == Rating(1, 1, 5.0, 4.0, 3.5, 4.5, 'Lovely morning tea', 1)