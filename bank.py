"""Week 6: a BankAccount class with deposits, withdrawals and history."""


class BankAccount:
    """A simple bank account.

    ``BankAccount(owner, opening_balance=0)`` creates an account.
    The opening balance must not be negative (ValueError).

    - ``deposit(amount)`` adds a positive amount and returns the new
      balance. Raises ValueError for zero or negative amounts.
    - ``withdraw(amount)`` removes a positive amount and returns the
      new balance. Raises ValueError for zero or negative amounts and
      for amounts larger than the balance.
    - ``balance`` is a property returning the current balance.
    - ``history`` is a property returning the list of transactions as
      ``("deposit", amount)`` / ``("withdraw", amount)`` tuples, in
      the order they happened. The opening balance is not a
      transaction and does not appear in the history.
    """

    def __init__(self, owner, opening_balance=0):
        raise NotImplementedError

    def deposit(self, amount):
        raise NotImplementedError

    def withdraw(self, amount):
        raise NotImplementedError

    @property
    def balance(self):
        raise NotImplementedError

    @property
    def history(self):
        raise NotImplementedError
