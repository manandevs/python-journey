# // Exercise: Private Attribute

# CREATE a class named 'BankAccount'
class BankAccount:

# CREATE a private attribute for balance
    def __init__(self, balance=0):
        self.__balance = balance

# CREATE a method to get the balance
    def get_balance(self):
        return self.__balance

# CREATE a method to update the balance
    def update_balance(self, amount):
        new_balance = self.__balance + amount

        if new_balance < 0:
            print("Insufficient balance")
            return

        self.__balance = new_balance

# Create an object and test the methods
account = BankAccount(1000)
print(account.get_balance())  # 1000

account.update_balance(500)   # deposit
print(account.get_balance())  # 1500

account.update_balance(-200)  # withdraw
print(account.get_balance())  # 1300

account.update_balance(-5000)  # Insufficient balance
print(account.get_balance())  # 1300