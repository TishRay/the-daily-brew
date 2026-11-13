from lib.tea import Tea

def test_tea_initialises():
    tea1 = Tea("Pumpkin Spice", 2)
    assert tea1.name == "Pumpkin Spice"
    assert tea1.day == 2

def test_tea_id_defaults_none():
    tea1 = Tea("Pumpkin Spice", 2)
    assert tea1.id == None

def test_2_teas_can_be_equal():
    tea1 = Tea("Pumpkin Spice", 2)
    tea2 = Tea("Pumpkin Spice", 2)
    assert tea1 == tea2

def test_tea_repr_works():
    tea1 = Tea("Pumpkin Spice", 2)
    assert repr(tea1) == "Tea(id:None, name:Pumpkin Spice, day:2)"