from lib.user import User

def test_user_initialises_with_correct_attributes():
    tea_drinker = User("Tea_Drinker", "HASHY")
    assert tea_drinker.username == "Tea_Drinker"
    assert tea_drinker.password_hash == "HASHY"

def test_user_id_defaults_to_none():
    tea_drinker = User("Tea_Drinker", "HASHY")
    assert tea_drinker.user_id == None

def test_two_users_with_same_attributes_are_equal():
    tea_drinker = User("Tea_Drinker", "HASHY")
    tea_drinker2 = User("Tea_Drinker", "HASHY")
    assert tea_drinker == tea_drinker2

def test_two_users_with_different_attributes_are_not_equal():
    tea_drinker = User("Tea_Drinker", "HASHY")
    tea_drinker2 = User("Beer_Drinker", "HASHY")
    assert tea_drinker != tea_drinker2

def test_user_repr_returns_correct_string():
    tea_drinker = User("Tea_Drinker", "HASHY")
    assert repr(tea_drinker) == "User(id:None, username:Tea_Drinker)"