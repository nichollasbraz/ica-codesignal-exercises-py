class Conta():

    def __init__(self):
        self.accounts = {}
        self.keys = {}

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

    def register_key(self, account_id: str, key: str) -> bool:
        if account_id is None or account_id == "":
            return False
        if account_id not in self.accounts:
            return False
        if key is None or key == "":
            return False

        if key in self.keys:
            return False

        total_keys = 0
        for owner in self.keys.values():
            if owner == account_id:
                total_keys += 1

        if total_keys >= 3:
            return False

        self.keys[key] = account_id

        return True
            