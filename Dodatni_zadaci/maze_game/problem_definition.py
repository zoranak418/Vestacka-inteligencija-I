from search_algorithms.interfaces import State, Action, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction, HeuristicFunction
from typing import List

class MazeState(State):
    def __init__(self, position, path_cost=0):
        """
        Params:
            param position: Torka (x, y) Koja predstavlja trenutnu poziciju u lavirintu.
            param path_cost: Kumulativna cena da se stigne do stanja (default 0).
        """
        pass

    def __str__(self) -> str:
        pass

    def __eq__(self, other: object) -> bool:
        pass

    def __hash__(self) -> int:
        return hash(self.position)


class MazeAction(Action):
    def __init__(self, direction):
        """
        Params:
            param direction: String koji označava u kom pravcu treba da idemo ('gore', 'dole', 'levo', 'desno').
        """
        pass

    def __str__(self) -> str:
        pass


class MazeActionsFunction(ActionsFunction):
    def __init__(self, maze):
        """
        Params:
            param maze: 2D lista gde je svako polje ili slobodno (0) ili blokirano (1).
        """
        pass

    def actions(self, state: MazeState) -> List[Action]:
        """
        Params:
            state: Trenutno stanje u kom se nalazimo
        Povratna vrednost:
            actions: Lista mogućih akcija iz trenutnog stanja
        """
        pass


class MazeResultFunction(ResultFunction):
    def result(self, state: MazeState, action: MazeAction) -> MazeState:
        """
        Params:
            state: Trenutno stanje u kom se nalazimo
            action: Akcija koju primenjujemo u datom stanju
        Povratna vrednost:
            new_state: Novo stanje u koje dolazimo primenom action u state
        """
        pass


class MazeGoalTestFunction(GoalTestFunction):
    def __init__(self, goal_position):
        """
        Params:
            goal_position: Torka (x, y) koja predstavlja ciljnu poziciju igre.
        """
        pass

    def is_goal_state(self, state: MazeState) -> bool:
        pass


class MazeStepCostFunction(StepCostFunction):
    def __init__(self, traps):
        """
        Params:
            traps: Rečnik gde su ključevi pozicije (x, y) zamki, a vrednosti 'cena' zamki
        """
        pass

    def cost(self, state: MazeState, action: MazeAction, next_state: MazeState) -> float:
        pass # Default cena je 1 ako nije zamka


class MazeHeuristicFunction(HeuristicFunction):
    def __init__(self, goal_position):
        """
        Params:
            goal_position: Torka (x, y) koja predstavlja ciljnu poziciju.
        """
        pass

    def h(self, state: MazeState) -> float:
        # Za heuristiku koristiti Manhattan (L1) distancu:
        # https://en.wikipedia.org/wiki/Taxicab_geometry#:~:text=In%20the%20two,in%20both%20coordinates.
        pass
