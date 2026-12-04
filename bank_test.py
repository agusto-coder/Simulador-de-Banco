import copy
from bank import User, BankAccount

# Registration Tests
def test_register_user():
    user = User()
    result = user.register("agusto_1111", "agusto_free")

    assert result is True
    assert ("agusto_1111", "agusto_free") in user.records.items()


def test_register_user_false():
    user = User()

    user.register("agusto1234", "agusto_crack")

    records_before = copy.deepcopy(user.records)

    result = user.register("agusto1234", "agusto_asda")

    assert result is False
    assert user.records == records_before


# ----------------------------------

# Login Tests
def test_log_in():
    user = User()

    user.register("agusto1234", "agusto_free")
    user.register("pedro_13", "free_fire")

    result = user.log_in("agusto1234", "agusto_crack")

    assert result is True
    assert user.can_access is True


def test_log_in_user_false():
    user = User()

    user.register("agusto1234", "agusto_crack")
    user.register("pedro_crack", "ardaguler")
    user.register("niño_queso", "sixseven")

    result = user.log_in("agusto_bestia", "incorrect_password")

    assert result is False
    assert user.can_access is False


def test_log_in_password_false():
    user = User()

    user.register("agusto1234", "agusto_crack")
    user.register("pedro_crack", "ardaguler")
    user.register("niño_queso", "sixseven")

    result = user.log_in("agusto1234", "incorrect_password")

    assert result is False
    assert user.can_access is False


# ----------------------------------
