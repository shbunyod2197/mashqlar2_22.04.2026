# 1
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} summa balansga qo'shildi")

    def withdraw(self, amount):
        self.balance -= amount
        print(f"{amount} summa balansdan olindi")

    def info(self):
        print(f"egasi: {self.owner}")
        print(f"balans: {self.balance}")


a = BankAccount("bunyod", 10000)
a.info()
a.deposit(100)
a.withdraw(100)
a.info()


# 2
class OnlineShop:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        print(f"Umumiy narx: {self.quantity + self.price}")

    def apply_discount(self, percent):
        print(f"Chegirmadan keyin: {self.quantity - percent}")


a = OnlineShop("Math", 100, 10)
a.total_price()
a.apply_discount(0.2)

# 3
class StudentGrade:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def check_pass(self):
        if self.grade >= 60:
            print(f"{self.name} o'tdi")
        else:
            print(f"{self.name} O'tmadi")

a = StudentGrade("Ali", 70 )
a.check_pass()

# 4
class CarFuel:
    def __init__(self, model, fuel):
        self.model = model
        self.fuel = fuel

    def drive(self, km):
        print(f"{km} yurildi, yoqilg'i: {km - self.fuel}")

    def refuel(self, amount):
        print(f"yoqilg'i to'ldirildi: {amount + self.fuel}")

a = CarFuel("BMW", 100)
a.drive(100)

# 5
class PasswordManager:
    def __init__(self, password):
        self.password = password

    def check_strengeth(self):
        if len(self.password) >= 6:
            print("Kuchli")
        else:
            print("Zaif")

    def changenew(self):
        print("Parol O'zgartirildi")

a = PasswordManager("iohgv;ioueh")
a.check_strengeth()
a.changenew()
