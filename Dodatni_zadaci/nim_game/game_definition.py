from typing import List
from game_algorithms.interfaces import GameState, Action, ActionsFunction, ResultFunction
from game_algorithms.game import Game
from nim_board import NimBoard

class NimState(GameState):
    def __init__(self, state: NimBoard, player_to_move: str):
        """Inicijalizacija NimState klase.
        Params:
            state (NimBoard): Trenutno stanje igre (tabla).
            player_to_move (str): Igrač koji je na potezu.
        """
        #TODO
        pass


class NimAction(Action):
    def __init__(self, pile_index: int, number_of_matches: int):
        """Inicijalizacija NimAction klase.
        Params:
            pile_index (int): Indeks gomile iz koje će se uzeti šibice.
            number_of_matches (int): Broj šibica koji će biti uzeti iz te gomile.
        """
        #TODO
        pass

    def __str__(self):
        #TODO
        pass

class NimActionsFunction(ActionsFunction):
    def actions(self, game_state: NimState) -> List[NimAction]:
        #TODO
        pass

    
class NimResultFunction(ResultFunction):
    def result(self, game_state: NimState, action: NimAction) -> NimState:
        #TODO
        # Kreiranje novog stanja sa smanjenim brojem šibica u odabranoj gomili
        pass
        
        # Promena igrača na potezu!
        
    
class NimGame(Game):
    def is_terminal(self, game_state: GameState) -> bool:
        """Vraća True ako je igra završena, tj. kada su sve gomile prazne."""
        #TODO
        pass

    def compute_utility(self, game_state: GameState) -> float:
        """Računanje korisnosti trenutnog stanja igre. 
        Koristimo heurističku funkciju za vrednovanje stanja."""
        #TODO
        pass

    
