"""
Šta je apstrakcija?

Apstrakcija nije direktno podržana u Pajtonu. Pozivanje 'magic' metoda, s druge strane,
dozvoljava apstrakciju.

Ako je apstraktni metod definisan u nadklasi, podklase koje ga naslade od nadklase će morati
imati sopstvenu implementaciju ovog metoda.

Apstraktni metod nadklase nikad neće biti pozvan od strane podklasa. 
Ali apstrakcija pomaže u održavanja slične strukture po svim podklasama.

U Pajtonu, metod overloading nije podržan, ali overriding radi očekivano.

"""

from abc import ABC, abstractmethod #biblioteka: Abstract Base Class


class Book(ABC):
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

    @abstractmethod
    def __str__(self):
        return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.get_price()}"


class Novel(Book):
    def __init__(self, title, quantity, author, price, pages):
        super().__init__(title, quantity, author, price)
        self.pages = pages
    
    def __str__(self):
       return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.get_price()}, Pages: {self.pages}"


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