"""
Šta su statičke metode?

Statičke metode su one koje vezane za klasu umesto za njene instance, dok su statička polja,
isto kao i metode, vezana za klasu.

Statičke metode se mogu pozivati i nad klasom i nad njenim instancama, dok nestatičke možemo samo nad instancama.

Proširićemo primer knjige tako da koristimo statičke metode i polja.

"""

class Book:
    total_books_sold = 0 # public atribut

    def __init__(self, title, quantity, author, price):
        self.title = title
        self.quantity = quantity
        self.author = author
        self._price = price # protected atribut
        self.__discount = 0.10 # privatni atribut
        Book.total_books_sold += quantity

    @staticmethod
    def equals(book1, book2):
        return book1.title == book2.title and book1.author == book2.author

    def set_discount(self, discount):
        self.__discount = discount

    def get_price(self):
        if Book.__discount:
            return self.__price * (1-self.__discount)
        return self._price

    def __str__(self):
        return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.__price}"
    
if __name__ == "__main__":
    book1 = Book('Book 1', 12, 'Author 1', 120)
    book2 = Book('Book 2', 18, 'Author 2', 220)

    print(Book.equals(book1, book2))
    print(book1.equals(book1, book2))
    print(f"Number of total sold books: {Book.total_books_sold}")