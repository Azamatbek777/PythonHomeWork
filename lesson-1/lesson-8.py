# =========================================
# 1-QISM: FARM MODELI (OOP + Inheritance)
# =========================================

class Animal:
    """
    Barcha hayvonlar uchun umumiy (ota) klass
    """
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} ovqat yeyapti.")

    def sleep(self):
        print(f"{self.name} uxlayapti.")

    def speak(self):
        print(f"{self.name} ovoz chiqarmoqda.")


class Cow(Animal):
    """
    Sigir klassi (Animal dan meros oladi)
    """
    def __init__(self, name, age, milk_per_day):
        super().__init__(name, age)
        self.milk_per_day = milk_per_day

    def speak(self):
        print(f"{self.name} 'Moo Moo' deb ovoz chiqardi.")

    def give_milk(self):
        print(f"{self.name} kuniga {self.milk_per_day} litr sut beradi.")


class Chicken(Animal):
    """
    Tovuq klassi
    """
    def __init__(self, name, age, eggs_per_day):
        super().__init__(name, age)
        self.eggs_per_day = eggs_per_day

    def speak(self):
        print(f"{self.name} 'Qoq-qoq' deb ovoz chiqardi.")

    def lay_eggs(self):
        print(f"{self.name} kuniga {self.eggs_per_day} ta tuxum qo'yadi.")


class Horse(Animal):
    """
    Ot klassi
    """
    def __init__(self, name, age, speed):
        super().__init__(name, age)
        self.speed = speed

    def speak(self):
        print(f"{self.name} 'Ihhhaaa' deb kishnadi.")

    def run(self):
        print(f"{self.name} {self.speed} km/soat tezlikda yuguradi.")


def farm_demo():
    print("=== FERMA MODELI ===")

    cow = Cow("Malla", 4, 15)
    chicken = Chicken("Oqcha", 2, 3)
    horse = Horse("Tulpor", 5, 60)

    animals = [cow, chicken, horse]

    for animal in animals:
        print("\n---")
        print(f"Nomi: {animal.name}")
        print(f"Yoshi: {animal.age}")
        animal.eat()
        animal.sleep()
        animal.speak()

        if isinstance(animal, Cow):
            animal.give_milk()
        elif isinstance(animal, Chicken):
            animal.lay_eggs()
        elif isinstance(animal, Horse):
            animal.run()


# =========================================
# 2-QISM: BANK DASTURI (OOP + File Handling)
# =========================================

import os


class Account:
    """
    Bank hisob raqami klassi
    """
    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def __str__(self):
        return f"Hisob raqami: {self.account_number}, Ism: {self.name}, Balans: {self.balance}"


class Bank:
    """
    Bank klassi - barcha hisoblarni boshqaradi
    """
    def __init__(self):
        self.accounts = {}
        self.load_from_file()

    def generate_account_number(self):
        return str(len(self.accounts) + 1001)

    def create_account(self, name, initial_deposit):
        if initial_deposit < 0:
            print("Boshlang'ich summa manfiy bo'lishi mumkin emas.")
            return

        account_number = self.generate_account_number()
        new_account = Account(account_number, name, initial_deposit)
        self.accounts[account_number] = new_account
        self.save_to_file()
        print("Hisob muvaffaqiyatli yaratildi!")
        print(new_account)

    def view_account(self, account_number):
        account = self.accounts.get(account_number)
        if account:
            print(account)
        else:
            print("Hisob topilmadi!")

    def deposit(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account:
            if amount > 0:
                account.balance += amount
                self.save_to_file()
                print("Pul qo'shildi!")
            else:
                print("Summani to'g'ri kiriting!")
        else:
            print("Hisob topilmadi!")

    def withdraw(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account:
            if 0 < amount <= account.balance:
                account.balance -= amount
                self.save_to_file()
                print("Pul yechildi!")
            else:
                print("Yetarli mablag' yo'q yoki noto'g'ri summa!")
        else:
            print("Hisob topilmadi!")

    def save_to_file(self):
        with open("accounts.txt", "w") as file:
            for acc in self.accounts.values():
                file.write(f"{acc.account_number},{acc.name},{acc.balance}\n")

    def load_from_file(self):
        if os.path.exists("accounts.txt"):
            with open("accounts.txt", "r") as file:
                for line in file:
                    account_number, name, balance = line.strip().split(",")
                    self.accounts[account_number] = Account(account_number, name, float(balance))


def bank_menu():
    bank = Bank()

    while True:
        print("\n=== BANK DASTURI ===")
        print("1. Hisob ochish")
        print("2. Hisobni ko'rish")
        print("3. Pul qo'shish")
        print("4. Pul yechish")
        print("5. Chiqish")

        choice = input("Tanlovni kiriting: ")

        if choice == "1":
            name = input("Ismingiz: ")
            deposit = float(input("Boshlang'ich summa: "))
            bank.create_account(name, deposit)

        elif choice == "2":
            acc_num = input("Hisob raqami: ")
            bank.view_account(acc_num)

        elif choice == "3":
            acc_num = input("Hisob raqami: ")
            amount = float(input("Summa: "))
            bank.deposit(acc_num, amount)

        elif choice == "4":
            acc_num = input("Hisob raqami: ")
            amount = float(input("Summa: "))
            bank.withdraw(acc_num, amount)

        elif choice == "5":
            print("Dasturdan chiqildi.")
            break

        else:
            print("Noto'g'ri tanlov!")


# =========================================
# ASOSIY ISHGA TUSHIRISH
# =========================================

if __name__ == "__main__":
    farm_demo()      # 1-qism ishlaydi
    bank_menu()      # 2-qism ishlaydi
