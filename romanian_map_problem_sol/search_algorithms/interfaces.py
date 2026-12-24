from abc import ABC, abstractmethod
from typing import Generic, List, TypeVar

"""
Ovaj modul sadrži interfejse za algoritme pretrage.

Klase:
    State: Apstraktna klasa koja definiše interfejs za stanje.
    Action: Apstraktna klasa koja definiše interfejs za akciju.
    ActionsFunction: Apstraktna klasa koja definiše interfejs za funkciju akcija.
    ResultFunction: Apstraktna klasa koja definiše interfejs za funkciju rezultata.
    GoalTestFunction: Apstraktna klasa koja definiše interfejs za testiranje cilja.
    StepCostFunction: Apstraktna klasa koja definiše interfejs za funkciju troška/cene koraka.
    HeuristicFunction: Apstraktna klasa koja definiše interfejs za heurističku funkciju.
"""

S = TypeVar("S", bound="State")
A = TypeVar("A", bound="Action")

class State(ABC):
    """Apstraktna klasa koja definiše interfejs Stanja."""

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        """ Proverava da li je neki drugi objekat jednak sa trenutnim objektom

        Params:
            other (object): drugi objekat.
        Povratna vrednost:
            bool: True ako je drugi objekat jednak trenutnom, u suprotnom False
        """
        pass

    @abstractmethod
    def __hash__(self) -> int:
        """Vraća heš vrednost trenutnog objekta
        Povratna vrednost:
            int: heš vrednost objekta.
        """
        pass

class Action(ABC):
    """Apstraktna klasa koja definiše interfejs Akcije."""

    @abstractmethod
    def __str__(self) -> str:
        """Vraća stringovsku reprezentaciju akcije.
        Povratna vrednost:
            str: String reprezentacija akcije
        """
        pass

class ActionsFunction(ABC, Generic[S, A]):
    """Apstraktna klasa koja definiše interfejs Funkcije akcija."""

    @abstractmethod
    def actions(self, state: S) -> List[A]:
        """ Vraća akcije koje mogu biti izvršene iz trenutnog stanja.
        Params:
            state (State): trenutno stanje.
        Povratna vrednost:
            List[Action]: akcije koje mogu biti izvršene iz trenutnog stanja.
        """
        pass

class ResultFunction(ABC, Generic[S, A]):
    """Apstraktna klasa koja definiše interfejs Funkcije rezultata."""

    @abstractmethod
    def result(self, state: S, action: A) -> S:
        """Vraća stanje koje je rezultat izvršavanja date akcije u datom stanju.
        Params:
            state (State): trenutno stanje.
            action (Action): izvršena akcija.
        Povratna vrednost:
            State: Stanje koje je rezultat izvršenja date akcije u datom stanju.
        """
        pass

class GoalTestFunction(ABC, Generic[S]):
    """Apstraktna klasa koja definiše interfejs Funkcije testiranja cilja."""

    @abstractmethod
    def is_goal_state(self, state: S) -> bool:
        """Vraća True ako je stanje ciljno.
        Params:
            state (State): trenutno stanje.
        Povratna vrednost:
            bool: True ako je stanje ciljno.
        """
        pass

class StepCostFunction(ABC, Generic[S, A]):
    """Apstraktna klasa koja definiše interfejs Funkcije troška/cene koraka."""

    @abstractmethod
    def cost(self, state: S, action: A, state1: S) -> float:
        """ Vraća 'cenu' preduzimanja akcije u stanju state da bi se postiglo stanje state1.
        Params:
            state (State): trenutno stanje.
            action (Action): akcija za izvršavanje.
            state1 (State): sledeće stanje.
        Povratna vrednost:
            float: Cena preduzimanja akcije u stanju state da bi se postiglo stanje state1.
        """
        pass


class HeuristicFunction(ABC, Generic[S]):
    """Apstraktna klasa koja definiše Heurističku funkciju."""

    @abstractmethod
    def h(self, state: S) -> float:
        """Vraća estimaciju cene da bi se stiglo do ciljnog stanja iz trenutnog stanja.
        Params:
            state (State): Trenutno stanje.
        Povratna vrednost:
            float: Heuristička estimacija cene da bi se stiglo do ciljnog stanja iz trenutnog.
        """
        pass
