from abc import ABC, abstractmethod

from game_algorithms.interfaces import GameState, Action
from game_definition import Connect4State, Connect4Action, Connect4ActionsFunction

class Agent: #Apstraknta klasa
    def __init__(self, game, mark, name):
        self.game = game
        self.mark = mark #Može biti recimo H i A oznake (Human i AI) ili bilo koje dve koje Vam odgovaraju
        self.name = name

    @abstractmethod
    def make_move(self, game_state: GameState) -> Action:
        """Akcija koju bi agent trebalo da preduzme.
        Params:
            game_state (GameState):Trenutno stanje igre.
        Povratna vrednost:
            Action: Akcija koju bi agent trebalo da preduzme.
        """
        pass

    def __str__(self) -> str:
        return self.name

class Human(Agent):
    def __init__(self, game, mark, name):
        super().__init__(game, mark, name)

    def make_move(self, game_state: GameState) -> Action:
        """Akcija koju bi agent trebalo da preduzme.
        Params:
            game_state (GameState):Trenutno stanje igre.
        Povratna vrednost:
            Action: Akcija koju bi agent trebalo da preduzme.
        """
        #Usloviti ga da unese validan red (onaj u kom ima jos sibica) i validan broj sibica za taj red
        #TODO
        
        pass

    
class AI(Agent):
    def __init__(self, game, mark, name):
        super().__init__(game, mark, name)

    def make_move(self, game_state: GameState) -> Action:
        """Akcija koju bi agent trebalo da preduzme.
        Params:
            game_state (GameState):Trenutno stanje igre.
        Povratna vrednost:
            Action: Akcija koju bi agent trebalo da preduzme.
        """
        #TODO
        pass
