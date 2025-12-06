from itertools import count
from subprocess import check_output

from .shit import *
from .shit2 import *
from .shit3 import *

class Bozor:
    def __init__(self):
        self.users = []
        self.products = []
        self.savat = []
        self.balance = 0

        self.products.append(Market('sabzavot', 'pomidor', '10', 8000, 40))
        self.products.append(Market('sabzavot', 'bodring', '12', 5000, 50))
        self.products.append(Market('meva','olma','10',4000,30))
        self.products.append(Market('meva','anor','4',7000,60))
        self.products.append(Market('shirinlik','chocolate','3',14000,23))
        self.products.append(Market('ichimlik','Pepsi','1',9000,100))


    def add_user(self):
        name = input("Name: ")
        age = int(input("Age: "))
        seria = input("Seria: ")

        uss = User(name,age,seria)
        self.users.append(uss)

    def view_users(self):
        count = 0
        for item in self.users:
            count += 1
            print(f'{count}) Name:{item.name} | Age:{item.age} | Seria:{item.seria}')

    def add_product(self):
        type = input("Type: ")
        tittle = input("Tittle:")
        for item in self.products:
            if item.tittle == tittle:
                print("Bunday mahsulot bor")
                return
            else:
                continue
        data_end = input("Data: ")
        price = int(input("Price: "))
        amount = int(input("Kg or Sht: "))

        prod = Market(type,tittle,data_end,price,amount)
        self.products.append(prod)

    def view_product(self):
        count = 0
        for item in self.products:
            count += 1
            print(f'{count}) Type:{item.type} | Tittle:{item.tittle} | Data:{item.data_end} | Price:{item.price} | Amount:{item.amount}')

    def add_box(self):
        tittle = input("Tittle: ")
        product = None
        for item in self.products:
            if item.tittle == tittle.lower():
                product = item
                break
        if not product:
            print("Mahsulot nomi xato kritildi")
            return

        price = product.price

        sht = int(input("Kg or Sht>> "))

        if sht > product.amount:
            print(f"Afsuski omborimizda {product.amount} kg/sht mahsulotimiz qolgan ):")
            return

        boxx = Paket(tittle,sht,price)
        self.savat.append(boxx)

        product.amount -= sht

    def view_box(self):
        count = 0
        for item in self.savat:
            count += 1
            print(f'{count}) Tittle:{item.tittle} | Sht:{item.sht}')





