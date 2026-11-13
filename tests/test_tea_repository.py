from lib.tea import Tea
from lib.tea_repository import TeaRepository

def test_all_returns_all_teas(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = TeaRepository(db_connection)
    assert repository.all() == [
        Tea('English Breakfast', 1, 1),
        Tea('Peppermint', 2, 2),
        Tea('Spiced Chai', 3, 3),
        Tea('Christmas Blend', 25, 4),
        Tea('Gingerbread', 25, 5)
    ]

def test_find_returns_tea_by_id(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = TeaRepository(db_connection)
    assert repository.find(4) == Tea('Christmas Blend', 25, 4)

def test_find_returns_none_if_id_doesnt_exist(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = TeaRepository(db_connection)
    assert repository.find(33) == None

def test_find_by_day_returns_single_tea_on_1st(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = TeaRepository(db_connection)
    assert repository.find_by_day(1) == [Tea('English Breakfast', 1, 1)]

def test_find_by_day_returns_multiple_teas_on_25th(db_connection):
    db_connection.seed("seeds/daily_brew_test.sql")
    repository = TeaRepository(db_connection)
    assert repository.find_by_day(25) == [Tea('Christmas Blend', 25, 4), Tea('Gingerbread', 25, 5)]