"""
Šta su 'magične' metode?

Pajton magične metoe, poznate i kao

Python magic methods (poznate i kao dunder metode, kraćeno od "double underscore"), 
su specijalne metode sa duplim donjim crtama na početku i na kraju njihovih imena.
Ove metode imaju predefinisanu svrhu i automatski se pozivaju u specifičnim situacijama, kao što je
kreiranje objekta, overloading operatora i prilagođavanje ponašanje objekta.

Neki od najčešće korišćenih magičnih metoda u Pajtonu:

__init__(self, ...): Konstruktor metoda se koristi za inicijalizaciju objekta kada se kreira. Poziva se automatski kada kreirate instancu klase.

__str__(self): Metoda za string reprezentaciju se koristi za vraćanje ljudski čitljive string reprezentacije objekta kada koristite str(obj) ili print(obj).

__repr__(self): Metoda za zvaničnu string reprezentaciju se koristi za vraćanje jednoznačne reprezentacije objekta. Poziva se kada koristite repr(obj).

__len__(self): Metoda se koristi za definisanje ponašanja ugrađene funkcije len() kada se primenjuje na objekat klase.

__getitem__(self, key): Ova metoda omogućava korišćenje operatora indeksiranja (npr., obj[key]) za objekte klase.

__setitem__(self, key, value): Ova metoda definiše kako postaviti vrednosti koristeći operator indeksiranja (npr., obj[key] = value).

__delitem__(self, key): Ova metoda definiše ponašanje kada koristite del ključnu reč za uklanjanje elemenata (npr., del obj[key]).

__iter__(self): Metoda iteratora omogućava definisanje prilagođenog ponašanja iteracije za objekte klase.

__next__(self): Ova metoda se koristi za specifikaciju šta treba da se desi kada pozovete next() na objektu iteratora kreiranom sa __iter__.

__enter__(self), __exit__(self, exc_type, exc_value, traceback): Ove metode se koriste za implementaciju kontekst menadžera, omogućavajući upravljanje resursima i izuzecima uz pomoć with iskaza.

__eq__(self, other), __ne__(self, other), __lt(self, other)__, itd.: Ove metode se koriste za definisanje prilagođenog ponašanja za poređenje objekata i aktiviraju se prilikom korišćenja operatora poređenja (npr., ==, !=, <, >).

__hash__(self): Ova metoda se koristi za definisanje ponašanja ugrađene funkcije hash() kada se primenjuje na objekat klase.

__add__(self, other), __sub__(self, other), itd.: Ove metode omogućavaju overload aritmetičkih operacija (npr., +, -) za objekte klase.

__call__(self, ...): Ova metoda omogućava da instanca klase bude pozivana kao da je funkcija.

Ovo je samo podskup mnogih magičnih metoda dostupnih u Pythonu. 
Implementacijom ovih metoda u prilagođenim klasama, možete prilagoditi njihovo ponašanje i potpuno iskoristiti
 Pythonove objektno-orijentisane karakteristike. Magične metode su moćan alat za kreiranje izražajnijih i intuitivnijih klasa u Pythonu.
"""

class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __str__(self):
        sign = '+' if self.imaginary >= 0 else '-'
        return f"{self.real} {sign} {abs(self.imaginary)}i"
    
    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)
    
    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)
    
    def __mul__(self, other):
        return ComplexNumber(self.real * other.real - self.imaginary * other.imaginary, 
                             self.real * other.imaginary + self.imaginary * other.real)
    
    def __eq__(self, other):
        return self.real == other.real and self.imaginary == other.imaginary
    
if __name__ == "__main__":
    a = ComplexNumber(2, 3)
    b = ComplexNumber(4, 5)

    print(a)
    print(b)
    print(a + b)
    print(a - b)
    print(a * b)
    print(a == b)