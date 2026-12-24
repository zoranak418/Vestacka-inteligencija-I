from typing import List, Tuple
from game_algorithms.interfaces import State

class NimBoard(State):
    """Klasa koja definiše tablu za igru Nim sa korisnim metodama"""
    def __init__(self, piles: List[int]) -> None:
        """Inicijalizacija NimBoard klase.
        Params:
            piles (List[int]): Lista koja sadrži broj šibica u svakom redu
        """
        self.piles = piles

    def clone(self) -> "NimBoard":
        """Kloniranje table.
        Returns:
            NimBoard: Klonirana tabla.
        """
        return NimBoard(self.piles[:])  # Kloniraj listu gomila
    
    def get_value(self, pile_index: int) -> int:
        """Vraća broj šibica u datom redu.
        Params:
            pile_index (int): Indeks reda
        Povratna vrednost:
            int: Broj šibica u datom redu.
        """
        return self.piles[pile_index]
    
    def set_value(self, pile_index: int, value: int) -> None:
        """Postavljanje novog broja šibica u datom redu.
        Params:
            pile_index (int): Indeks gomile.
            value (int): Novi broj šibica u redu
        """
        self.piles[pile_index] = value

    def is_game_over(self) -> bool:
        """Proverava da li je igra završena.
        Povratna vrednost:
            bool: True ako su svi redovi prazni (kraj igre).
        """
        return all(pile == 0 for pile in self.piles)

    def __str__(self) -> str:
        """Vraća stringovsku reprezentaciju redova u igri Nim.
        Povratna vrednost:
            str: Stringovska reprezentacija stanja igre.
        """
        return " | ".join(str(pile) for pile in self.piles)
    

    def heuristic_evaluation(self) -> float:
        """Heuristička funkcija za Nim, zasnovana na broju šibica u redovima."""
        score = 0
        for pile in self.piles:
            if pile > 1:
                score += pile  # Više šibica u gomili je lošije za igrača, pa povećavamo skor
        return score 
