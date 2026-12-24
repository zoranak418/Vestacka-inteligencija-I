from typing import List
from search_algorithms.interfaces import State, Action, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction

class RomanianMapState(State):
    def __init__(self, name):
        self.name = name

    def __str__(self) -> str:
        return self.name

    def __eq__(self, other: object) -> bool:
        return isinstance(other, RomanianMapState) and self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)
    
    
class RomanianMapAction(Action):
    def __init__(self, to_city):
        self.to_city = to_city

    def __str__(self) -> str:
        return f"Idi do {self.to_city}"
    
    
class RomanianMapActionsFunction(ActionsFunction[RomanianMapState, RomanianMapAction]):
    def __init__(self, city_connections: list[tuple[str, str, int]]):
        self.city_connections = city_connections

    def actions(self, state: RomanianMapState) -> List[RomanianMapAction]:
        # Proveravamo da stanje predstavlja grad na rumunskoj mapi.
        assert isinstance(state, RomanianMapState)
        actions: list[RomanianMapAction] = []
        # Svaka veza sadrzi dva grada i cenu puta; cena nam ovde nije potrebna.
        for (city1, city2, _) in self.city_connections:
            # Ako smo na prvom kraju puta, mozemo otici u drugi grad.
            if city1 == state.name:
                actions.append(RomanianMapAction(city2))
            # Put je dvosmeran: proveravamo i da li smo na drugom kraju.
            elif city2 == state.name:
                actions.append(RomanianMapAction(city1))
        # Vracamo moguce akcije; nijednu jos ne biramo niti izvrsavamo.
        return actions
        

class RomanianMapResultFunction(ResultFunction[RomanianMapState, RomanianMapAction]):
    def result(self, state: RomanianMapState, action: RomanianMapAction) -> RomanianMapState:
        assert isinstance(state, RomanianMapState)
        assert isinstance(action, RomanianMapAction)
        return RomanianMapState(action.to_city)
    
class RomanianMapGoalTestFunction(GoalTestFunction[RomanianMapState]):
    def is_goal_state(self, state: RomanianMapState):
        assert isinstance(state, RomanianMapState)
        return state.name == "Bucharest"
    
class RomanianMapStepCostFunction(StepCostFunction[RomanianMapState, RomanianMapAction]):
    def __init__(self, city_connections: list[tuple[str, str, int]]):
        self.city_connections = city_connections

    def cost(self, state: RomanianMapState, action: RomanianMapAction, state1: RomanianMapState) -> float:
        assert isinstance(state, RomanianMapState)
        assert isinstance(action, RomanianMapAction)
        assert isinstance(state1, RomanianMapState)
        for (city1, city2, cost) in self.city_connections:
            if (city1 == state.name and city2 == state1.name) or (city2 == state.name and city1 == state1.name):
                return cost
        raise Exception(f"Invalid state transition: {state} to {state1}")