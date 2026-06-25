class bankAccount:
    """cmplete bank account with all classes included"""

    """CLASS ATTRIBUTES"""
    bank_name = "Pybank"
    interestrate = 0.04
    _total_accounts = 0

    def _init_(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance
        self._transactions =[]
        bankAccount._total_accounts +=1
        self.account_id = bankAccount._total_accounts
        


