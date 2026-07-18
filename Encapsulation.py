class BankAccount:
    def __init__(self, balance):
        self.__balance = balance 

    def deposit(self, amount):
        self.__balance += amount
        print("Deposit ho gaya")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdraw ho gaya")
        else:
            print("Insufficient balance")
            
    def get_balance(self):
        return self.__balance
    
acc = BankAccount(1000)

acc.deposit(500)
acc.withdraw(300)

print("Balance:", acc.get_balance())