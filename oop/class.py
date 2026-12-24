"""

Šta su klase i objekti?

Pajton, kao i svaki drugi OOP jezik, dozvoljava definiciju klasa i kreiranje objekata.
Ugrađene Pajton klase su najčešće korišćeni tipovi podataka, poput stringova, listi, rečnika, itd..

Klasa je kolekcija instanciranih promenljivih i povezanih metoda koje definišu određeni tip objekta.

Klasu možete posmatrati kao neki šablon (template) objekta.
Atributi su imena koja se daju promenljivama koje čine klasu.

Instanca klase sa definisanim skupom osobina se naziva objekata. Kao rezultat, ista klasa se može koristiti
za konstruiranje koliko god objekata je potrebno.

U nastavku je dat primet definicije klase u Pajtonu:

"""

class Book:
    # konstruktor klase
    def __init__(self, title, quantity, author, price):
        # definicija atributa klase
        # self se odnosi na trenutnu instancu klase (this u Javi je ekvivalent)
        self.title = title
        self.quantity = quantity
        self.author = author
        self.price = price

    # toString metod u Pajtonu
    # sve klase je implicitno nasleđuju od object klase
    #pa možemo overrido-vati njegov __str__ metod
    def __str__(self):
        return f"Book: {self.title}, Quantity: {self.quantity}, Author: {self.author}, Price: {self.price}"


if __name__ == "__main__":
    book1 = Book('Book 1', 12, 'Author 1', 120)
    book2 = Book('Book 2', 18, 'Author 2', 220)
    book3 = Book('Book 3', 28, 'Author 3', 320)
    print(book1)
    print(book2)
    print(book3)