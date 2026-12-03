import pytest

from bank import BankAccount


def test_new_account_defaults_to_zero_balance():
    acct = BankAccount("Ada")
    assert acct.balance == 0
    assert acct.history == []


def test_opening_balance_is_not_a_transaction():
    acct = BankAccount("Ada", 100)
    assert acct.balance == 100
    assert acct.history == []


def test_negative_opening_balance_rejected():
    with pytest.raises(ValueError):
        BankAccount("Ada", -10)


def test_deposit_returns_and_sets_new_balance():
    acct = BankAccount("Ada", 100)
    assert acct.deposit(50) == 150
    assert acct.balance == 150
    assert acct.history == [("deposit", 50)]


def test_withdraw_returns_and_sets_new_balance():
    acct = BankAccount("Ada", 100)
    assert acct.withdraw(30) == 70
    assert acct.balance == 70
    assert acct.history == [("withdraw", 30)]


def test_history_records_transactions_in_order():
    acct = BankAccount("Ada", 100)
    acct.deposit(50)
    acct.withdraw(20)
    acct.deposit(2.5)
    assert acct.history == [("deposit", 50), ("withdraw", 20), ("deposit", 2.5)]
    assert acct.balance == pytest.approx(132.5)


def test_withdraw_more_than_balance_rejected():
    acct = BankAccount("Ada", 40)
    with pytest.raises(ValueError):
        acct.withdraw(41)
    assert acct.balance == 40
    assert acct.history == []


@pytest.mark.parametrize("bad", [0, -5])
def test_deposit_rejects_non_positive_amounts(bad):
    acct = BankAccount("Ada", 10)
    with pytest.raises(ValueError):
        acct.deposit(bad)
    assert acct.balance == 10


@pytest.mark.parametrize("bad", [0, -5])
def test_withdraw_rejects_non_positive_amounts(bad):
    acct = BankAccount("Ada", 10)
    with pytest.raises(ValueError):
        acct.withdraw(bad)
    assert acct.balance == 10
