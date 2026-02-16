# 6-mashq
class Rectangle:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b

    def perimeter(self):
        return 2 * (self.a + self.b)

# 7-mashq
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

# 8-mashq
class Phone:
    def call(self, number):
        print(f"{number} raqamiga qo‘ng‘iroq qilinmoqda")

# 9-mashq
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Mening ismim {self.name}")

# 10-mashq
class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

    def run_program(self):
        print(f"{self.brand} dastur ishga tushirdi")
