from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass

class rectangle(shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length * self.breadth

class circle(shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14 * self.radius**2  

obj=rectangle(2,4)
print("rectangle area:",obj.area())
obj2=circle(3)  
print("circle area:",obj2.area()) 

from abc import ABC, abstractmethod 
class Vehicle(ABC):
    @abstractmethod    
    def start_engine(self):
        pass
class Car(Vehicle):    
    def start_engine(self):       
        return "Car engine started with - Vroom!"
class Bike(Vehicle):    
    def start_engine(self):        
        return "Bike engine started with - Brrr!"

objcar=Car()
objbike=Bike()
print("car: ",objcar.start_engine())
print("bike: ",objbike.start_engine())

from abc import ABC, abstractmethod

# Abstract Class
class BankAccount(ABC):

    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def display(self):
        print("Account Number :", self.account_number)
        print("Account Holder :", self.account_holder)
        print("Balance        :", self.balance)


# Child Class - Savings Account
class SavingsAccount(BankAccount):

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance.")


# Child Class - Current Account
class CurrentAccount(BankAccount):

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        overdraft_limit = 5000

        if amount <= self.balance + overdraft_limit:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Overdraft limit exceeded.")


# Creating Objects
saving = SavingsAccount("S101", "Anu", 10000)
current = CurrentAccount("C201", "Rahul", 5000)

print("------ Savings Account ------")
saving.display()
saving.deposit(2000)
saving.withdraw(3000)
saving.display()

print("\n------ Current Account ------")
current.display()
current.deposit(1000)
current.withdraw(3000)
current.display()

class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount):
        pass
class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print("Processing credit card payment")
        print("Amount paid:", amount)
class UPIPayment(Payment):
    def make_payment(self, amount):
        print("Processing UPI payment")
        print("Amount paid:", amount)
class NetBankingPayment(Payment):
    def make_payment(self, amount):
        print("Processing net banking payment")
        print("Amount paid:", amount)

obj = CreditCardPayment()
obj1 = UPIPayment()
obj2 = NetBankingPayment()
obj.make_payment(500)
print()
obj1.make_payment(1000)
print()
obj2.make_payment(2000)


class Notification(ABC):
    @abstractmethod
    def send(self):
        pass
class EmailNotification(Notification):
    def send(self):
        print("Sending notification through Email")
class SMSNotification(Notification):
    def send(self):
        print("Sending notification through SMS")
class PushNotification(Notification):
    def send(self):
        print("Sending notification through Push Notification")

obj1 = EmailNotification()
obj2 = SMSNotification()
obj3 = PushNotification()
obj1.send()
obj2.send()
obj3.send()

class FoodOrder(ABC):
    @abstractmethod
    def place_order():
        pass
    @abstractmethod
    def calculate_bill():
        pass
    
class VegOrder(FoodOrder):
    def __init__(self,price,quantity):
        self.price=price
        self.quantity=quantity
    def place_order(self):
        print("\nVeg Order placed")
    def calculate_bill(self):
        a=self.price*self.quantity
        print(f"the price of {self.quantity} of veg food is {self.price}")
class NonVegOrder(FoodOrder):
    def __init__(self,price,quantity):
        self.price=price
        self.quantity=quantity
    def place_order(self):
        print("\nNon Veg Order placed")
    def calculate_bill(self):
        a=self.price*self.quantity
        print(f"the price of {self.quantity} of non veg food is {self.price}")

obj=VegOrder(500,5)
obj2=NonVegOrder(600,5)
obj.place_order()
obj.calculate_bill()
obj2.place_order()
obj2.calculate_bill()


class LoginSystem(ABC):
    @abstractmethod
    def login(self):
        pass
class AdminLogin(LoginSystem):
    def login(self):
        print("Admin login successful")
class UserLogin(LoginSystem):
    def login(self):
        print("User login successful")

obj = AdminLogin()
obj1 = UserLogin()
obj.login()
obj1.login()