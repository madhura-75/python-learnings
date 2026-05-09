

#class is a blueprint for creating objects. It defines a set of attributes and methods that the objects created from the class will have.
#object is an instance of a class. It is created using the class and can have its own unique attributes and methods.

class BankAccount:

   bankname = "ABC Bank" #class variable

   def __init__(self,name, account_number, balance): # __init__ is a special method that is called when an object is created from the class. It is used to initialize the attributes of the object.
       self.name = name #self is a reference to the current instance of the class. It is used to access the attributes and methods of the class.
       self.account_number = account_number #self referring to same object
       self.__balance = balance # __balance is a private variable, it can only be accessed within the class and not outside the class. It is used to store the balance of the account and is not accessible to the user.

   def show_details(self):
      print("Name:", self.name)
      print("Account Number:", self.account_number)
      print("Balance:", self.__balance)

    
   def deposit(self, amount):
      self.__balance += amount
      print("Amount deposited:", amount)
    
   def getbalance(self):
      return self.__balance   
   
   def withdraw(self, amount):
      if self.__balance >= amount:
         self.__balance -= amount
         print("Amount withdrawn:", amount)
      else:
         print("Insufficient balance")


   


madhura_account = BankAccount("Madhura", "1234567890", 1000) #creating an object from the class
dhoni_account = BankAccount("Dhoni", "0987654321", 7000000000000)
print(madhura_account.name) #accessing the attributes of the object

madhura_account.show_details() #accessing the method of the object
madhura_account.deposit(500) #accessing the method of the object
print(madhura_account.getbalance()) #accessing the method of the object

#close the account
# del madhura_account #deleting the object

# print(BankAccount.bankname) #accessing the class variable
print(madhura_account.bankname) #accessing the class variable through the object
print(dhoni_account.bankname) #accessing the class variable through the object

dhoni_account.withdraw(1000) #accessing the method of the object
print(dhoni_account.getbalance()) #accessing the method of the object

madhura_account.__balance = 3000
print(madhura_account.__balance) # this will create a new attribute balance for the object madhura_account and will not change the value of __balance which is a private variable

print(madhura_account.getbalance()) # this will print the value of __balance which is 1500 and not 3000 because __balance is a private variable and cannot be accessed outside the class.


#inheritance is a mechanism in which a new class is derived from an existing class. The new class is called the child class and the existing class is called the parent class. The child class inherits the attributes and methods of the parent class and can also have its own unique attributes and methods.

class SavingsAccount(BankAccount): #SavingsAccount is a child class of BankAccount
   def addinterest(self):
      interest_amount = self.getbalance() * 0.06;
      self.deposit(interest_amount)
      print("Interest amount: for savings account", interest_amount)
   
class CurrentAccount(BankAccount): #CurrentAccount is a child class of BankAccount
   def addinterest(self):
      interest_amount = self.getbalance() * 0.03;
      self.deposit(interest_amount)
      print("Interest amount: for current account", interest_amount)
   
class SalaryAccount(BankAccount): #SalaryAccount is a child class of BankAccount
   def addinterest(self):
      interest_amount = self.getbalance() * 0.08;
      self.deposit(interest_amount)
      print("Interest amount: for salary account", interest_amount)


harsha = SavingsAccount("Harsha", "1111111111", 5000)
mahii= CurrentAccount("Mahii", "2222222222", 10000)
sathya= SalaryAccount("Sathya", "3333333333", 15000)


harsha.addinterest() #accessing the method of the child class
print(harsha.getbalance()) #accessing the method of the parent class





