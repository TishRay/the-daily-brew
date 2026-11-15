from lib.user import User
from lib.user_repository import UserRepository

def test_find_returns_user_by_id(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = UserRepository(db_connection)
    assert repository.find(1) == User("test_user_1", "placeholder_hash_1", 1)

def test_find_returns_none_for_nonexistent_id(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = UserRepository(db_connection)
    assert repository.find(9) == None

def test_find_by_username_returns_user(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = UserRepository(db_connection)
    assert repository.find_by_username("test_user_1") == User("test_user_1", "placeholder_hash_1", 1)

def test_find_by_username_returns_none_for_nonexistent_username(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = UserRepository(db_connection)
    assert repository.find_by_username("random") == None

def test_create_adds_user_to_database(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = UserRepository(db_connection)
    assert repository.add("tea_lover", "il0veT") == 3
    assert repository.find_by_username("tea_lover") == User("tea_lover", "il0veT", 3)