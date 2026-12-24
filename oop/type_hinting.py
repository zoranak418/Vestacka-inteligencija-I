"""
Šta je nagoveštaj tipa ('type hinting')?

To je osobina Pajtona koja dozvoljava da se specificira očekivani tip podatka za sve promenljive,
parametre funkcija i povratne vrednosti. Pruža način da proširimo svoj kod sa hintovima u vezi tipova
vrednosti koje varijable i funkcije treba da obrade. Ovo nije prinudno od strane Python interpretera
u vremenu izvršavanja, već se primarno koriste za dokumentaciju koda, statističku analizu od strane 
specijalnih alata (poput pylint, flake8, black) i unapređenje razvojnih okruženja.
U Javi je to recimo Checkstyle alat

"""

from typing import List, Tuple, Dict, Set, Optional

# Integeri
x: int = 42

# Floatovi
y: float = 3.14

# Stringovi
name: str = "John"

# Boolean
flag: bool = True

# Liste
numbers: List[int] = [1, 2, 3, 4, 5]

# Torke
point: Tuple[float, float] = (3.0, 4.0)

# Rečnici
person: Dict[str, int] = {'age': 30, 'height': 180}

# Skupovi
fruits: Set[str] = {'apple', 'banana', 'cherry'}

# Klase
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

john: Person = Person("John", 30)

# Opcionalni tipovi
message: Optional[str] = None

# Tipovi parametara funkcija i povratne vrednosti
def add(x: int, y: int) -> int:
    return x + y

# Nagoveštaj tipa za podrazumevani parametar
def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


