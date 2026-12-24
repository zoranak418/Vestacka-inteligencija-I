from .interfaces import State, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction, HeuristicFunction

"""

Ovaj modul sadrži definiciju problema pretraživanja.


Klase:
    Problem: Klasa koja definiše problem pretraživanja.

"""
class Problem:

    def __init__(self, initial_state: State, 
                 actions_function: ActionsFunction, 
                 result_function: ResultFunction, 
                 goal_test_function: GoalTestFunction, 
                 step_cost_function: StepCostFunction, 
                 heuristic_function: HeuristicFunction = None):
        """Inicijalizacija problema.
        Params:
            initial_state (object): Početno stanje.
            actions_function (object): Funkcija akcija.
            result_function (object): Funkcija rezultata.
            goal_test (object): Test cilja.
            step_cost_function (StepCostFunction): Funkcija troška koraka.
            heuristic_function (HeuristicFunction): Heuristička funkcija, podrazumevano je None.
        """
        assert initial_state is not None, "Inicijalno stanje ne može biti None"
        assert isinstance(initial_state, State), "Inicijalno stanje mora biti instanca klase State"
        assert isinstance(actions_function, ActionsFunction), "Funkcija akcija mora biti instanca klase ActionsFunction"
        assert isinstance(result_function, ResultFunction), "Funkcija rezultata mora biti instanca klase ResultFunction"
        assert isinstance(goal_test_function, GoalTestFunction), "Test cilja mora biti instanca klase GoalTestFunction"
        assert isinstance(step_cost_function, StepCostFunction), "Funkcija troška koraka mora biti instanca klase StepCostFunction"
        assert heuristic_function is None or isinstance(heuristic_function, HeuristicFunction), \
            "Heuristicka funkcija mora biti instanca klase HeuristicFunction"

        self.initial_state = initial_state
        self.actions_function = actions_function
        self.result_function = result_function
        self.goal_test_function = goal_test_function
        self.step_cost_function = step_cost_function
        self.heuristic_function = heuristic_function
        self.is_informed = heuristic_function is not None 
    
    def __str__(self):
        return f"Informed: {self.is_informed}"
    