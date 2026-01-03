class BankAccount :
    def __init__(self,account_holder_name,initial_balance =0 ):
        self.account_holder_name = account_holder_name
        self.balance = initial_balance


    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Transaction Successful. {amount} Deposited to your account.")
        else :
            print("Transaction Failed")
    
    
    def withdraw(self,amount):
        if amount > 0:
            if amount > self.balance :
                print("Insufficient Funds")
            else :
                self.balance -= amount
                print(f"Transaction successful.Available balance is {self.balance}.")
        else :
            print("Invalid withdrawal amount.")


    def display_balance(self):
        print(f"{self.account_holder_name}'s account has a current balance of {self.balance}.Thank you for banking with us.")



#Test scripts

print("Creating Account")

myaccount = BankAccount("Chanindu")
myaccount.deposit(10000)
myaccount.withdraw(500)
myaccount.withdraw(60000)
myaccount.display_balance()