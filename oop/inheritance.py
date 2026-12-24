"""
Šta je nasleđivanje?

Nasleđivanje se smatra najznačajnijom karakteristikom OOP-a.
Sposobnost klase da nasledi metode ili osobine druge klase se naziva nasleđivanje.

Podklasa/dete klasa je klasa koja nasleđuje, dok je nadklasa/roditelj klasa ona od koje se nasleđuju metode
i/ili atributi. 

Dodate su dve nove klase u našim primerima: Novel i Academic.

Nezavisno da li je knjiga klasifikovana kao novela ili akademska, može imati identične atribute poput naslova i autora,
kao i metode poput get_price() i set_discount(). Ponovno pisanje istog koda je traćenjeg vremena, truda i memorije. 

The subclass or child class is the class that inherits. The superclass or parent class 
is the class from which methods and/or attributes are inherited.

Šta je to Polimorfizam?

Polimorfizam se odnosi na sposobnost podklase da prilagodi metod koji već postoji u nadklasi svojim potrebama. Odnosno,
podklasa može koristiti metod njene nadklase kakva jeste ili je modifikovati ako je potrebno

"""

class Book:
    def __init__(self, title, quantity, author, price):
        self.title = title
        self.quantity = quantity
        self.author = author
        self._price = price
        self.__discount = None

    def set_discount(self, discount):
        self.__discount = discount

    def get_price(self):
        if self.__discount:
            return self._price * (1-self.__discount)
        return self._price

    def __str__(self):
        return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.get_price()}"


class Novel(Book):
    def __init__(self, title, quantity, author, price, pages):
        super().__init__(title, quantity, author, price)
        self.pages = pages


class Academic(Book):
    def __init__(self, title, quantity, author, price, branch):
        super().__init__(title, quantity, author, price)
        self.branch = branch

    def __str__(self):
        return f"Book: {self.title}, Branch: {self.branch}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.get_price()}"


if __name__ == "__main__":
    novel1 = Novel('Two States', 20, 'Chetan Bhagat', 200, 187)
    novel1.set_discount(0.20)

    academic1 = Academic('Python Foundations', 12, 'PSF', 655, 'IT')

    print(novel1)
    print(academic1)