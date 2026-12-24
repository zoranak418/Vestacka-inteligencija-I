from abc import ABC, abstractmethod
from typing import List

class State(ABC):
    """Apstraktna klasa za definiciju Stanja"""

    @abstractmethod
    def __str__(self) -> str:
        """Stringovska reprezentacija stanja"""
        pass

class GameState(State):
    """Klasa koja reprezentuje stanje igre."""

    def __init__(self, state: State, player_to_move: object) -> None:
        """Inicijalizacija GameState klase.
        Params:
            state (State): Trenutno stanje.
            player_to_move (object): Igrac na potezu.
        """
        super()
        self.state = state
        self.player_to_move = player_to_move

    def __str__(self) -> str:
        """Stringovska reprezentacija stanja"""
        return f"{self.state}\nIgrac na potezu: {self.player_to_move}"


class Action(ABC):
    """Apstraktna klasa za definiciju Akcije"""

    @abstractmethod
    def __str__(self) -> str:
        """Stringovska reprezentacija akcije"""
        pass

class ActionsFunction(ABC):
    """Apstraktna klasa za definiciju Funkcije Akcija."""

    @abstractmethod
    def actions(self, game_state: GameState) -> List[Action]:
        """Vraća akcije koje se mogu izvesti iz datog stanja.
        Params:
            state (GameState): Trenutno stanje.
        Returns:
            List[Action]: Lista akcije koje se mogu izvrsiti iz datog stanja.
        """
        pass

class ResultFunction(ABC):
    """Apstraktna klasa za definiciju Rezultujuce funkcije"""

    @abstractmethod
    def result(self, game_state: GameState, action: Action) -> GameState:
        """Vraća stanje koje je rezultat izvrsenja date akcije u datom stanju.
        Params:
            game_state (GameState): Trenutno stanje.
            action (Action): Akcija koju treba izvrsiti.
        Povratna vrednost:
            GameState: Stanje koje je rezultat izvrsenja date akcije u datom stanju.
        """
        pass
