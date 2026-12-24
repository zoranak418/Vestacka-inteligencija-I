"""
Šta je enkapsulacija?

Enkapsulacije je proces sprečavanja klijenata da pristupe određenim osobinama, kojima se može samo
pristupiti kroz specifične metode. U Pajtonu se enkapsulacija postiže konvencijom imenovanja.
Modifikatori pristupa su:
    - privatni atributi imaju prefiks __ 
    - protected atributi imaju prefiks _
    - public atributi nemaju nikakav prefiks

Da bi se kreirala privatna i protected polja Pajton koristi modifikaciju imena atributa ('name mangling').  

"""

class Book:
    def __init__(self, title, quantity, author, price):
        self.title = title
        self.quantity = quantity
        self.author = author
        self._price = price # protected atribut
        self.__discount = 0.10 # privatni atribut

    def set_discount(self, discount):
        self.__discount = discount

    def get_price(self):
        if self.__discount:
            return self._price * (1-self.__discount)
        return self._price

    def __str__(self):
        return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self._price}"


if __name__ == "__main__":
    book1 = Book('Book 1', 12, 'Author 1', 120)

    print(book1.title)
    print(book1.quantity)
    print(book1.author)
    print(book1.get_price())
    print(book1._Book__discount) # name mangling
    print(book1.__discount) # [šta će se desiti ovde?]