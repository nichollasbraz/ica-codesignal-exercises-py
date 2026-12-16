class Conta():

    def __init__(self):
        self.accounts = {}

    def create_account(self, account_id: str, name: str, initial_balance: int) -> bool:
        if account_id is None or account_id == "":
            return False
        if name is None or name == "":
            return False
        if initial_balance is None or initial_balance == "":
            return False
        if account_id in self.accounts:
            return False
        if initial_balance <= 0:
            return False

        self.account_id = account_id
        self.name = name
        self.initial_balance = initial_balance

        self.accounts[account_id] = {
            "name": self.name,
            "initial_balance": initial_balance
        }
        return True