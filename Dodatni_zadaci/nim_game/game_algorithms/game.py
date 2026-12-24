from abc import ABC, abstractmethod

from .interfaces import GameState,  Action, ActionsFunction, ResultFunction

class Game(ABC):

    def __init__(self, actions_function: ActionsFunction, result_function: ResultFunction,
                 max_player: bool = True,
                 alpha_beta_pruning: bool = False, max_depth: int = None) -> None:
        """Inicijalizujemo klasu Game.
        Params:
            actions_function (ActionsFunction): Funkcija akcija.
            result_function (ResultFunction): Funkcija rezultata.
            max_player (bool): Da li je agentov zadatak minimizacija ili maksimizacija. Default je True (maksimizacija).
            alpha_beta_pruning (bool, optional): Da li se koristi alfa-beta odsecanje. Default je False.
            max_depth (int, optional): Maksimalna dubina stabla. Default je None.
        """
        self.actions_function = actions_function
        self.result_function = result_function
        self.max_player = max_player
        self.alpha_beta = alpha_beta_pruning
        self.max_depth = max_depth

    @abstractmethod
    def is_terminal(self, game_state: GameState) -> bool:
        """Vraća  da li je dato stanje završno.
        Params:
            state (GameState): Trenutno stanje igre.
        Povratna vrednost:
            bool: True ako je dato stanje završno.
        """
        pass

    @abstractmethod
    def compute_utility(self, game_state: GameState) -> float:
        """ Vraća koliko je stanje korisno. Metod može biti pozvan ukoliko je stanje završno 
        (tada se vraća rezultat pobednika) ili kada stanje nije završno (pa se tada vraća heuristička vrednost stanja).
        Params:
            state (GameState): Trenutno stanje igre.
        Povratna vrednost:
            float: 'Korisnost' datog stanja.
        """
        pass

    def minimax_decision(self, state: GameState) -> Action:
        """ Vraća akciju koju trenutni igrač treba da odigra.
        Params:
            state (GameState): Trenutno stanje igre.
        Povratna vrednost:
            Action: Akcija koju igrač treba da odigra.
        """
        #TODO
        pass
    
    def __max_value(self, state: GameState, alpha: float = None, beta: float = None, depth: int = None) -> float:
        """ Vraća maksimalnu vrednost datog stanja u minimax algoritmu.
        Params:
            state (GameState): Trenutno stanje igre.
            alpha (float): Alfa vrednost (za odsecanje).
            beta (float): Beta vrednost (za odsecanje).
            depth (int): Trenutna dubina u minimax stablu.
        Povratna vrednost:
            float: Maksimalna vrednost datog stanja u minimax algoritmu.
        """
        #TODO
        pass
    
    def __min_value(self, state: GameState, alpha: float = None, beta: float = None, depth: int = None) -> float:
        """Vraća minimalnu vrednost datog stanja u minimax algoritmu
        Params:
            state (GameState): Trenutno stanje igre.
            alpha (float): Alfa vrednost (za odsecanje).
            beta (float): Beta vrednost (za odsecanje).
            depth (int): Trenutna dubina u minimax stablu.
        Povratna vrednost:
            float: Minimalna vrednost datog stanja u minimax algoritmu.
        """
        #TODO
        pass
