class BankAccount:

    def __init__(self):
       self.AccountHolder="Rahul"
       self._BankName="SBI"
       self.__Balance="100000"

    def DisplayDetails(self):
        print("The bank holder name is",self.AccountHolder)
        print("The bank name is",self._BankName)

    def DisplayBalance(self):
        print("The Account Balance is",self.__Balance)

Account = BankAccount()

Account.DisplayDetails()
Account.DisplayBalance()
#print(Account.DisplayBalance());