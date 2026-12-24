from search_algorithms.interfaces import State, Action, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction, HeuristicFunction
from typing import List
import math

class MazeState(State):
    def __init__(self, position, path_cost=0):
        """
        Params:
            param position: Torka (x, y) Koja predstavlja trenutnu poziciju u lavirintu.
            param path_cost: Kumulativna cena da se stigne do stanja (default 0).
        """
        self.position = position
        self.path_cost = path_cost

    def __str__(self) -> str:
        return f"({self.position[0]}, {self.position[1]})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, type(self)):
            return NotImplemented
        return self.position == other.position and self.path_cost == other.path_cost

    def __hash__(self) -> int:
        return hash(self.position)


class MazeAction(Action):
    def __init__(self, direction):
        """
        Params:
            param direction: String koji označava u kom pravcu treba da idemo ('gore', 'dole', 'levo', 'desno').
        """
        self.direction = direction

    def __str__(self) -> str:
        return self.direction


class MazeActionsFunction(ActionsFunction):
    def __init__(self, maze):
        """
        Params:
            param maze: 2D lista gde je svako polje ili slobodno (0) ili blokirano (1).
        """
        self.maze = maze

    def actions(self, state: MazeState) -> List[Action]:
        """
        Params:
            state: Trenutno stanje u kom se nalazimo
        Povratna vrednost:
            actions: Lista mogućih akcija iz trenutnog stanja
        """
        actionList = []
        # Napomena: u ovom rešenju je uzeto da x predstavlja indeks reda u matrici, a y indeks kolone.
        # Mogli smo uzeti i nešto drugačije. U zadatku nije tačno određeno.
        x, y = state.position[0], state.position[1]
        if x > 0 and self.maze[x-1][y] == 0:
            actionList.append(MazeAction('gore'))
        if x < len(self.maze) - 1 and self.maze[x+1][y] == 0:
            actionList.append(MazeAction('dole'))
        if y > 0 and self.maze[x][y-1] == 0:
            actionList.append(MazeAction('levo'))
        if y < len(self.maze[0]) - 1 and self.maze[x][y+1] == 0:
            actionList.append(MazeAction('desno'))
        return actionList


class MazeResultFunction(ResultFunction):
    def result(self, state: MazeState, action: MazeAction) -> MazeState:
        """
        Params:
            state: Trenutno stanje u kom se nalazimo
            action: Akcija koju primenjujemo u datom stanju
        Povratna vrednost:
            new_state: Novo stanje u koje dolazimo primenom action u state
        """
        x, y = state.position[0], state.position[1]
        if (action.direction == 'gore'):
            return MazeState((x - 1, y))
        if (action.direction == 'dole'):
            return MazeState((x + 1, y))
        if (action.direction == 'levo'):
            return MazeState((x, y - 1))
        return MazeState((x, y + 1))


class MazeGoalTestFunction(GoalTestFunction):
    def __init__(self, goal_position):
        """
        Params:
            goal_position: Torka (x, y) koja predstavlja ciljnu poziciju igre.
        """
        self.goal_position = goal_position

    def is_goal_state(self, state: MazeState) -> bool:
        assert isinstance(state, MazeState)
        return state.position == self.goal_position


class MazeStepCostFunction(StepCostFunction):
    def __init__(self, traps):
        """
        Params:
            traps: Rečnik gde su ključevi pozicije (x, y) zamki, a vrednosti 'cena' zamki
        """
        self.traps = traps

    def cost(self, state: MazeState, action: MazeAction, next_state: MazeState) -> float:
        if next_state.position in self.traps:
            return self.traps[next_state.position]
        return 1


class MazeHeuristicFunction(HeuristicFunction):
    def __init__(self, goal_position):
        """
        Params:
            goal_position: Torka (x, y) koja predstavlja ciljnu poziciju.
        """
        self.goal_position = goal_position

    def h(self, state: MazeState) -> float:
        # Za heuristiku koristiti Manhattan (L1) distancu:
        # https://en.wikipedia.org/wiki/Taxicab_geometry#:~:text=In%20the%20two,in%20both%20coordinates.
        return abs(state.position[0] - self.goal_position[0]) + abs(state.position[1] - self.goal_position[1])
