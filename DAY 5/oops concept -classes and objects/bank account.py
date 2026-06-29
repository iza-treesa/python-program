class bankaccount:
    #constructor
    def __init__(self,balance,name):
        self.name=name
        self._balance=balance
    def get_balance(self):
        return self._balance
    def set_balance(self,amount):
        if amount>0:
            self._balance+=amount
        else:
            print("invalid balance amount")
account=bankaccount(500,"iza")
#print(account._balance)
print(account.get_balance())
account.set_balance(500)
print("total after adding",account.get_balance())